import 'package:sqflite/sqflite.dart';

/// The local SQLite database, created on first launch and upgraded in place
/// by numbered migrations (see [migrations]); upgrades never drop user data.
///
/// ```text
///  version 1 (training log)
///  profile 1 ──< routines 1 ──< exercises 1 ──< workout_sets
///
///  version 2 (user data for the AI features)
///  profile 1 ──1 lifestyle
///  profile 1 ──< training_availability          (one row per weekday)
///  profile 1 ──< injuries                       (one row per body area)
///  profile 1 ──< preferred_activities >── 1 activity_types   (lookup)
///  profile 1 ──< strength_baselines   >── 1 movements        (lookup)
///  profile 1 ──< calibration_sessions 1 ──< calibration_sets >── movements
/// ```
///
/// Referential integrity is enforced by SQLite itself (`PRAGMA foreign_keys`):
/// * deleting a routine deletes its exercises (`ON DELETE CASCADE`), but
/// * an exercise with logged sets cannot be deleted (`ON DELETE RESTRICT`),
///   so a routine whose exercises have history cannot be deleted either.
///   The app then offers to archive it, or to delete the history explicitly.
abstract final class AppDatabase {
  static const fileName = 'gym_tracker.db';
  static const version = 2;

  /// Opens (and on first use creates) the database at [path] with [factory].
  /// Tests pass `inMemoryDatabasePath` and the FFI factory.
  static Future<Database> open(DatabaseFactory factory, String path) =>
      factory.openDatabase(
        path,
        options: OpenDatabaseOptions(
          version: version,
          // Foreign keys are off by default in SQLite: turn them on for every
          // connection, before anything else runs.
          onConfigure: (db) => db.execute('PRAGMA foreign_keys = ON'),
          // A new install runs every migration in order, so a fresh database
          // and an upgraded one always end up with the same schema.
          onCreate: (db, version) => _migrate(db, 0, version),
          onUpgrade: _migrate,
        ),
      );

  /// Runs the migrations after [from] up to [to], inside the transaction
  /// sqflite opens for onCreate / onUpgrade: if anything fails, the database
  /// stays exactly as it was.
  static Future<void> _migrate(Database db, int from, int to) async {
    final batch = db.batch();
    for (var v = from + 1; v <= to; v++) {
      for (final statement in migrations[v]!) {
        batch.execute(statement);
      }
    }
    await batch.commit(noResult: true);
  }

  /// Every schema change, by the version it introduces. Never edit a released
  /// migration: add a new version instead. (Also in docs/DATABASE.md.)
  static const migrations = <int, List<String>>{1: schemaV1, 2: schemaV2};

  /// Version 1: the training log.
  static const schemaV1 = [
    // 1. The single user of the app (personal use): always id = 1.
    '''
CREATE TABLE profile (
  id               INTEGER PRIMARY KEY CHECK (id = 1),
  display_name     TEXT    NOT NULL CHECK (length(trim(display_name)) BETWEEN 1 AND 50),
  birth_date       TEXT    NOT NULL CHECK (birth_date GLOB '[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]'),
  sex              TEXT    NOT NULL CHECK (sex IN ('male', 'female', 'unspecified')),
  height_cm        REAL    NOT NULL CHECK (height_cm BETWEEN 50 AND 272),
  body_weight_kg   REAL    NOT NULL CHECK (body_weight_kg BETWEEN 20 AND 400),
  experience_level TEXT    NOT NULL CHECK (experience_level IN ('beginner', 'intermediate', 'advanced')),
  goal             TEXT    NOT NULL CHECK (goal IN ('strength', 'muscle_gain', 'fat_loss', 'general_fitness')),
  weight_unit      TEXT    NOT NULL DEFAULT 'kg' CHECK (weight_unit IN ('kg', 'lb')),
  created_at       TEXT    NOT NULL DEFAULT (datetime('now')),
  updated_at       TEXT    NOT NULL DEFAULT (datetime('now'))
)''',
    // 2. Training plans. Archived routines (archived_at set) are hidden but
    //    keep their history.
    '''
CREATE TABLE routines (
  id          INTEGER PRIMARY KEY AUTOINCREMENT,
  profile_id  INTEGER NOT NULL DEFAULT 1
              REFERENCES profile (id) ON UPDATE CASCADE ON DELETE RESTRICT,
  name        TEXT    NOT NULL CHECK (length(trim(name)) BETWEEN 1 AND 60),
  description TEXT    CHECK (description IS NULL OR length(description) <= 500),
  archived_at TEXT,
  created_at  TEXT    NOT NULL DEFAULT (datetime('now')),
  updated_at  TEXT    NOT NULL DEFAULT (datetime('now'))
)''',
    // Two active routines cannot share a name (case-insensitive).
    '''
CREATE UNIQUE INDEX routines_active_name_uq
  ON routines (profile_id, name COLLATE NOCASE) WHERE archived_at IS NULL''',
    // 3. Exercises of a routine, in the order given by position.
    '''
CREATE TABLE exercises (
  id           INTEGER PRIMARY KEY AUTOINCREMENT,
  routine_id   INTEGER NOT NULL
               REFERENCES routines (id) ON UPDATE CASCADE ON DELETE CASCADE,
  name         TEXT    NOT NULL CHECK (length(trim(name)) BETWEEN 1 AND 60),
  muscle_group TEXT    CHECK (muscle_group IS NULL OR muscle_group IN
                 ('chest', 'back', 'shoulders', 'biceps', 'triceps', 'legs',
                  'glutes', 'core', 'full_body', 'other')),
  target_sets  INTEGER CHECK (target_sets IS NULL OR target_sets BETWEEN 1 AND 20),
  target_reps  INTEGER CHECK (target_reps IS NULL OR target_reps BETWEEN 1 AND 100),
  position     INTEGER NOT NULL CHECK (position >= 1),
  archived_at  TEXT,
  created_at   TEXT    NOT NULL DEFAULT (datetime('now')),
  updated_at   TEXT    NOT NULL DEFAULT (datetime('now'))
)''',
    'CREATE INDEX exercises_routine_idx ON exercises (routine_id, position)',
    '''
CREATE UNIQUE INDEX exercises_active_name_uq
  ON exercises (routine_id, name COLLATE NOCASE) WHERE archived_at IS NULL''',
    // 4. Every set lifted. RESTRICT: history is never deleted by accident.
    '''
CREATE TABLE workout_sets (
  id           INTEGER PRIMARY KEY AUTOINCREMENT,
  exercise_id  INTEGER NOT NULL
               REFERENCES exercises (id) ON UPDATE CASCADE ON DELETE RESTRICT,
  performed_on TEXT    NOT NULL CHECK (performed_on GLOB '[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]'),
  set_number   INTEGER NOT NULL CHECK (set_number >= 1),
  weight_kg    REAL    NOT NULL CHECK (weight_kg BETWEEN 0 AND 1000),
  reps         INTEGER NOT NULL CHECK (reps BETWEEN 1 AND 200),
  created_at   TEXT    NOT NULL DEFAULT (datetime('now')),
  UNIQUE (exercise_id, performed_on, set_number)
)''',
    '''
CREATE INDEX workout_sets_date_idx ON workout_sets (performed_on)''',
  ];

  /// Version 2: what the AI features need to know about the user. Only new
  /// tables, so upgrading keeps every existing row untouched. Everything here
  /// belongs to the profile and is deleted with it (ON DELETE CASCADE).
  static const schemaV2 = [
    // Lookup: cardio activities and sports. `met` is the approximate energy
    // cost (metabolic equivalent) the prediction step can use.
    '''
CREATE TABLE activity_types (
  code TEXT PRIMARY KEY,
  kind TEXT NOT NULL CHECK (kind IN ('cardio', 'sport')),
  met  REAL NOT NULL CHECK (met BETWEEN 1 AND 20)
) WITHOUT ROWID''',
    '''
INSERT INTO activity_types (code, kind, met) VALUES
  ('walking', 'cardio', 3.5), ('running', 'cardio', 9.8),
  ('cycling', 'cardio', 7.5), ('swimming', 'cardio', 7.0),
  ('rowing', 'cardio', 7.0), ('elliptical', 'cardio', 5.0),
  ('jump_rope', 'cardio', 11.0), ('hiking', 'cardio', 6.0),
  ('football', 'sport', 7.0), ('basketball', 'sport', 6.5),
  ('volleyball', 'sport', 4.0), ('tennis', 'sport', 7.3),
  ('martial_arts', 'sport', 10.3), ('dancing', 'sport', 5.0),
  ('yoga', 'sport', 2.5)''',
    // Lookup: movements used to measure strength. `pattern` links each
    // barbell lift to the lighter dumbbell movement beginners calibrate with.
    '''
CREATE TABLE movements (
  code    TEXT PRIMARY KEY,
  kind    TEXT NOT NULL CHECK (kind IN ('compound', 'calibration')),
  pattern TEXT NOT NULL CHECK (pattern IN
            ('squat', 'hinge', 'horizontal_push', 'vertical_push', 'horizontal_pull'))
) WITHOUT ROWID''',
    '''
INSERT INTO movements (code, kind, pattern) VALUES
  ('squat', 'compound', 'squat'),
  ('bench_press', 'compound', 'horizontal_push'),
  ('deadlift', 'compound', 'hinge'),
  ('overhead_press', 'compound', 'vertical_push'),
  ('barbell_row', 'compound', 'horizontal_pull'),
  ('goblet_squat', 'calibration', 'squat'),
  ('dumbbell_bench_press', 'calibration', 'horizontal_push'),
  ('dumbbell_romanian_deadlift', 'calibration', 'hinge'),
  ('dumbbell_shoulder_press', 'calibration', 'vertical_push'),
  ('dumbbell_row', 'calibration', 'horizontal_pull')''',
    // 1:1 with profile: work, sleep and everyday movement.
    '''
CREATE TABLE lifestyle (
  profile_id          INTEGER PRIMARY KEY
                      REFERENCES profile (id) ON UPDATE CASCADE ON DELETE CASCADE,
  work_schedule       TEXT    NOT NULL CHECK (work_schedule IN
                        ('day', 'night', 'rotating', 'flexible', 'none')),
  occupation_activity TEXT    NOT NULL CHECK (occupation_activity IN
                        ('sedentary', 'standing', 'physical')),
  work_hours_per_week INTEGER NOT NULL CHECK (work_hours_per_week BETWEEN 0 AND 100),
  sleep_hours         REAL    NOT NULL CHECK (sleep_hours BETWEEN 3 AND 14),
  daily_steps         INTEGER NOT NULL CHECK (daily_steps BETWEEN 0 AND 60000),
  created_at          TEXT    NOT NULL DEFAULT (datetime('now')),
  updated_at          TEXT    NOT NULL DEFAULT (datetime('now'))
)''',
    // Which weekdays the user can train (1 = Monday … 7 = Sunday) and for how
    // long. One row per day, so each day can have its own duration.
    '''
CREATE TABLE training_availability (
  profile_id INTEGER NOT NULL
             REFERENCES profile (id) ON UPDATE CASCADE ON DELETE CASCADE,
  weekday    INTEGER NOT NULL CHECK (weekday BETWEEN 1 AND 7),
  minutes    INTEGER NOT NULL CHECK (minutes BETWEEN 15 AND 240),
  PRIMARY KEY (profile_id, weekday)
) WITHOUT ROWID''',
    // Current injuries or pain, one per body area.
    '''
CREATE TABLE injuries (
  id         INTEGER PRIMARY KEY AUTOINCREMENT,
  profile_id INTEGER NOT NULL
             REFERENCES profile (id) ON UPDATE CASCADE ON DELETE CASCADE,
  body_area  TEXT    NOT NULL CHECK (body_area IN
               ('neck', 'shoulder', 'elbow', 'wrist', 'upper_back',
                'lower_back', 'hip', 'knee', 'ankle', 'other')),
  severity   TEXT    NOT NULL CHECK (severity IN ('mild', 'moderate', 'severe')),
  notes      TEXT    CHECK (notes IS NULL OR length(notes) <= 200),
  created_at TEXT    NOT NULL DEFAULT (datetime('now')),
  UNIQUE (profile_id, body_area)
)''',
    // Many-to-many: the activities the user enjoys or already does.
    '''
CREATE TABLE preferred_activities (
  profile_id    INTEGER NOT NULL
                REFERENCES profile (id) ON UPDATE CASCADE ON DELETE CASCADE,
  activity_code TEXT    NOT NULL
                REFERENCES activity_types (code) ON UPDATE CASCADE ON DELETE RESTRICT,
  PRIMARY KEY (profile_id, activity_code)
) WITHOUT ROWID''',
    // The best known working weight per movement. `source` says where it
    // came from: typed by the user, measured in a calibration session, or
    // estimated by the app (accessories, step 4). `feedback` is the user's
    // "too light / too heavy" once they have used it.
    '''
CREATE TABLE strength_baselines (
  profile_id    INTEGER NOT NULL
                REFERENCES profile (id) ON UPDATE CASCADE ON DELETE CASCADE,
  movement_code TEXT    NOT NULL
                REFERENCES movements (code) ON UPDATE CASCADE ON DELETE RESTRICT,
  weight_kg     REAL    NOT NULL CHECK (weight_kg BETWEEN 0 AND 1000),
  reps          INTEGER NOT NULL CHECK (reps BETWEEN 1 AND 20),
  rir           INTEGER CHECK (rir IS NULL OR rir BETWEEN 0 AND 5),
  source        TEXT    NOT NULL CHECK (source IN ('reported', 'calibration', 'estimated')),
  feedback      TEXT    CHECK (feedback IS NULL OR feedback IN ('too_light', 'ok', 'too_heavy')),
  updated_at    TEXT    NOT NULL DEFAULT (datetime('now')),
  PRIMARY KEY (profile_id, movement_code)
) WITHOUT ROWID''',
    // A light test session for beginners: planned, then completed with one
    // measured set per movement.
    '''
CREATE TABLE calibration_sessions (
  id           INTEGER PRIMARY KEY AUTOINCREMENT,
  profile_id   INTEGER NOT NULL
               REFERENCES profile (id) ON UPDATE CASCADE ON DELETE CASCADE,
  status       TEXT    NOT NULL DEFAULT 'planned'
               CHECK (status IN ('planned', 'completed')),
  completed_on TEXT    CHECK (completed_on IS NULL OR
                 completed_on GLOB '[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]'),
  created_at   TEXT    NOT NULL DEFAULT (datetime('now')),
  CHECK ((status = 'completed') = (completed_on IS NOT NULL))
)''',
    // At most one planned session at a time.
    "CREATE UNIQUE INDEX calibration_sessions_planned_uq "
        "ON calibration_sessions (profile_id) WHERE status = 'planned'",
    // What the user lifted in the calibration session and how hard it felt:
    // reps in reserve (RIR, "how many more could you have done"; 5 = 5+).
    '''
CREATE TABLE calibration_sets (
  session_id    INTEGER NOT NULL
                REFERENCES calibration_sessions (id) ON UPDATE CASCADE ON DELETE CASCADE,
  movement_code TEXT    NOT NULL
                REFERENCES movements (code) ON UPDATE CASCADE ON DELETE RESTRICT,
  weight_kg     REAL    NOT NULL CHECK (weight_kg BETWEEN 0 AND 1000),
  reps          INTEGER NOT NULL CHECK (reps BETWEEN 1 AND 20),
  rir           INTEGER NOT NULL CHECK (rir BETWEEN 0 AND 5),
  PRIMARY KEY (session_id, movement_code)
) WITHOUT ROWID''',
  ];
}
