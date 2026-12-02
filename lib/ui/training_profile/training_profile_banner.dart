import 'package:flutter/material.dart';
import 'package:go_router/go_router.dart';
import 'package:provider/provider.dart';

import '../../routing/routes.dart';
import '../core/app_theme.dart';
import '../core/labels.dart';
import '../core/view_models/training_profile_controller.dart';

/// A reminder at the top of Routines while the training profile is not
/// answered, or while a planned calibration has not been recorded. It
/// disappears (animated) once there is nothing left to do.
class TrainingProfileBanner extends StatelessWidget {
  const TrainingProfileBanner({super.key});

  @override
  Widget build(BuildContext context) {
    final l10n = context.l10n;
    final profile = context.watch<TrainingProfileController>().profile;
    final (title, text, action, route, icon) = switch (profile) {
      null => (null, null, null, null, null),
      final p when !p.isAnswered => (
        l10n.tpBannerTitle,
        l10n.tpBannerText,
        l10n.start,
        Routes.trainingProfile,
        Icons.auto_awesome,
      ),
      final p when p.calibrationPending => (
        l10n.calibrationBannerTitle,
        l10n.calibrationBannerText,
        l10n.record,
        Routes.calibration,
        Icons.tune,
      ),
      _ => (null, null, null, null, null),
    };
    final scheme = Theme.of(context).colorScheme;
    return AnimatedSize(
      duration: AppTheme.medium,
      curve: Curves.easeOutCubic,
      child: title == null
          ? const SizedBox(width: double.infinity)
          : Card(
              color: scheme.primaryContainer,
              child: InkWell(
                onTap: () => context.push(route!),
                child: Padding(
                  padding: const EdgeInsets.all(AppTheme.space4),
                  child: Row(
                    children: [
                      CircleAvatar(
                        backgroundColor: scheme.primary,
                        foregroundColor: scheme.onPrimary,
                        child: Icon(icon),
                      ),
                      const SizedBox(width: AppTheme.space3),
                      Expanded(
                        child: Column(
                          crossAxisAlignment: CrossAxisAlignment.start,
                          children: [
                            Text(
                              title,
                              style: Theme.of(context).textTheme.titleSmall
                                  ?.copyWith(color: scheme.onPrimaryContainer),
                            ),
                            Text(
                              text!,
                              style: Theme.of(context).textTheme.bodySmall
                                  ?.copyWith(color: scheme.onPrimaryContainer),
                            ),
                          ],
                        ),
                      ),
                      const SizedBox(width: AppTheme.space2),
                      FilledButton(
                        onPressed: () => context.push(route!),
                        child: Text(action!),
                      ),
                    ],
                  ),
                ),
              ),
            ),
    );
  }
}
