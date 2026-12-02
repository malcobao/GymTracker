import 'package:flutter/foundation.dart';

import '../../data/repositories/training_profile_repository.dart';
import '../../domain/models/enums.dart';
import '../../domain/models/training_enums.dart';
import '../../domain/models/training_profile.dart';
import '../../domain/models/user_profile.dart';
import '../../utils/result.dart';
import '../core/view_models/session_controller.dart';
import '../core/view_models/training_profile_controller.dart';

/// The steps of the questionnaire, in order. Extension point: the goals
/// onboarding adds its own step here.
enum TrainingStep { lifestyle, availability, health, strength }

/// Why the current step cannot move on yet (shown under the step).
enum StepProblem { missingChoice, noDays, noLifts, incompleteLift }

/// One lift as typed: either field may still be empty or invalid.
typedef LiftInput = ({double? weightKg, int? reps, bool touched});

/// State of the training-profile questionnaire. Each answer starts from what
/// is saved (or a sensible default) and everything is saved in one go at the
/// end, so leaving halfway changes nothing.
class TrainingProfileViewModel extends ChangeNotifier {
  TrainingProfileViewModel({
    required this._repository,
    required this._session,
    required this._controller,
  }) {
    final saved = _controller.profile;
    final lifestyle = saved?.lifestyle;
    schedule = lifestyle?.workSchedule;
    occupation = lifestyle?.occupationActivity;
    workHours = lifestyle?.workHoursPerWeek ?? 40;
    sleepHours = lifestyle?.sleepHours ?? 7;
    dailySteps = lifestyle?.dailySteps ?? 6000;
    days = {...?saved?.availability.map((d) => d.weekday)};
    minutes = saved == null || saved.availability.isEmpty
        ? 60
        : (saved.minutesPerWeek / saved.daysPerWeek / 5).round() * 5;
    level = _session.profile?.experienceLevel ?? ExperienceLevel.beginner;
    injuries = {
      for (final i in saved?.injuries ?? const <Injury>[]) i.bodyArea: i,
    };
    activities = {...?saved?.activities};
    // On unless the user already finished a calibration.
    planCalibration = saved?.calibration?.status != CalibrationStatus.completed;
  }

  final TrainingProfileRepository _repository;
  final SessionController _session;
  final TrainingProfileController _controller;

  // ---- answers ----
  WorkSchedule? schedule;
  OccupationActivity? occupation;
  late int workHours;
  late double sleepHours;
  late int dailySteps;
  late Set<int> days;
  late int minutes;
  late ExperienceLevel level;
  late Map<BodyArea, Injury> injuries;
  late Set<ActivityType> activities;
  late bool planCalibration;

  /// The baselines already saved (typed or measured), to prefill the lifts.
  TrainingProfile? get saved => _controller.profile;

  // ---- navigation ----
  int _index = 0;
  TrainingStep get step => TrainingStep.values[_index];
  int get stepNumber => _index + 1;
  int get stepCount => TrainingStep.values.length;
  bool get isFirst => _index == 0;
  bool get isLast => _index == stepCount - 1;

  StepProblem? _problem;
  StepProblem? get problem => _problem;

  bool _saving = false;
  bool get saving => _saving;

  void update(VoidCallback change) {
    change();
    _problem = null;
    notifyListeners();
  }

  void toggleDay(int weekday) => update(
    () => days.contains(weekday) ? days.remove(weekday) : days.add(weekday),
  );

  void toggleInjury(BodyArea area) => update(
    () => injuries.containsKey(area)
        ? injuries.remove(area)
        : injuries[area] = Injury(
            bodyArea: area,
            severity: InjurySeverity.mild,
          ),
  );

  void setInjury(Injury injury) =>
      update(() => injuries[injury.bodyArea] = injury);

  void toggleActivity(ActivityType a) => update(
    () => activities.contains(a) ? activities.remove(a) : activities.add(a),
  );

  void back() {
    if (isFirst) return;
    _index--;
    _problem = null;
    notifyListeners();
  }

  /// Moves to the next step if this one is valid. [lifts] are the typed
  /// lifts (strength step only).
  bool next(Map<Movement, LiftInput> lifts) {
    _problem = validate(step, lifts);
    if (_problem == null && !isLast) _index++;
    notifyListeners();
    return _problem == null;
  }

  StepProblem? validate(TrainingStep step, Map<Movement, LiftInput> lifts) =>
      switch (step) {
        TrainingStep.lifestyle when schedule == null || occupation == null =>
          StepProblem.missingChoice,
        TrainingStep.availability when days.isEmpty => StepProblem.noDays,
        TrainingStep.strength when level != ExperienceLevel.beginner =>
          _liftProblem(lifts),
        _ => null,
      };

  static StepProblem? _liftProblem(Map<Movement, LiftInput> lifts) {
    final touched = lifts.values.where((l) => l.touched);
    if (touched.any((l) => l.weightKg == null || l.reps == null)) {
      return StepProblem.incompleteLift;
    }
    return touched.isEmpty ? StepProblem.noLifts : null;
  }

  /// Saves every answer in one transaction. Returns null on success.
  Future<Exception?> save(Map<Movement, LiftInput> lifts) async {
    if (!next(lifts)) return null;
    final beginner = level == ExperienceLevel.beginner;
    _saving = true;
    notifyListeners();
    final result = await _repository.saveTrainingProfile(
      TrainingProfileDraft(
        experienceLevel: level,
        lifestyle: Lifestyle(
          workSchedule: schedule!,
          occupationActivity: occupation!,
          workHoursPerWeek: workHours,
          sleepHours: sleepHours,
          dailySteps: dailySteps,
        ),
        availability: [
          for (final d in days.toList()..sort()) AvailableDay(d, minutes),
        ],
        injuries: injuries.values.toList(),
        activities: activities,
        reportedLifts: beginner
            ? const []
            : [
                for (final MapEntry(key: m, value: l) in lifts.entries)
                  if (l.touched)
                    StrengthBaseline(
                      movement: m,
                      weightKg: l.weightKg!,
                      reps: l.reps!,
                      source: BaselineSource.reported,
                    ),
              ],
        planCalibration: beginner && planCalibration,
      ),
    );
    _saving = false;
    notifyListeners();
    switch (result) {
      case Ok():
        final profile = _session.profile;
        if (profile != null && profile.experienceLevel != level) {
          _session.profileChanged(_withLevel(profile, level));
        }
        await _controller.load();
        return null;
      case Error(:final error):
        return error;
    }
  }

  static UserProfile _withLevel(UserProfile p, ExperienceLevel level) =>
      UserProfile(
        displayName: p.displayName,
        birthDate: p.birthDate,
        sex: p.sex,
        heightCm: p.heightCm,
        bodyWeightKg: p.bodyWeightKg,
        experienceLevel: level,
        goal: p.goal,
        weightUnit: p.weightUnit,
      );
}
