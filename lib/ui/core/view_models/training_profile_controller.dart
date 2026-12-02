import 'package:flutter/foundation.dart';

import '../../../data/local/database_changes.dart';
import '../../../data/repositories/training_profile_repository.dart';
import '../../../domain/models/training_profile.dart';
import '../../../utils/result.dart';

/// The user's training data, shared by every screen that shows it (the
/// reminder card on Routines, Settings, the questionnaire). It reloads after
/// any write to the database, e.g. "Delete all data".
class TrainingProfileController extends ChangeNotifier {
  TrainingProfileController(this._repository, this._changes) {
    _changes.addListener(load);
  }

  final TrainingProfileRepository _repository;
  final DatabaseChanges _changes;

  TrainingProfile? _profile;

  /// Null while loading for the first time (or if loading failed).
  TrainingProfile? get profile => _profile;

  bool _disposed = false;

  Future<void> load() async {
    final result = await _repository.getTrainingProfile();
    if (_disposed) return;
    if (result case Ok(:final value)) {
      _profile = value;
      notifyListeners();
    }
  }

  @override
  void dispose() {
    _disposed = true;
    _changes.removeListener(load);
    super.dispose();
  }
}
