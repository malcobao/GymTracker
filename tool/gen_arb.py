"""Writes lib/l10n/app_en.arb and app_es.arb (all texts of the app).

Run from the project root: python tool/gen_arb.py, then flutter gen-l10n.
Keeping both languages side by side here makes missing translations
impossible.
"""
import json

S = {}


def k(key, en, es, ph=None):
    assert key not in S, 'duplicate key: ' + key
    S[key] = (en, es, ph)


I = {'type': 'int'}
T = {'type': 'String'}
N = {'type': 'num', 'format': 'decimalPattern'}

k('appTitle', 'Gym Tracker', 'Gym Tracker')
# navigation
k('navRoutines', 'Routines', 'Rutinas')
k('navStatistics', 'Statistics', 'Estadísticas')
k('navReports', 'Reports', 'Reportes')
k('navSettings', 'Settings', 'Ajustes')
# common
k('cancel', 'Cancel', 'Cancelar')
k('save', 'Save', 'Guardar')
k('create', 'Create', 'Crear')
k('delete', 'Delete', 'Eliminar')
k('edit', 'Edit', 'Editar')
k('archive', 'Archive', 'Archivar')
k('restore', 'Restore', 'Restaurar')
k('tryAgain', 'Try again', 'Reintentar')
k('loading', 'Loading', 'Cargando')
k('nameLabel', 'Name', 'Nombre')
k('descriptionLabel', 'Description (optional)', 'Descripción (opcional)')
# validation
k('errRequired', 'This field is required', 'Este campo es obligatorio')
k('errTooLong', 'Use at most {max} characters',
  'Usa como máximo {max} caracteres', {'max': I})
k('errNotANumber', 'Enter a number', 'Escribe un número')
k('errNotWholeNumber', 'Enter a whole number', 'Escribe un número entero')
k('errOutOfRange', 'Must be between {min} and {max}',
  'Debe estar entre {min} y {max}', {'min': N, 'max': N})
k('errDuplicateName', 'That name already exists', 'Ese nombre ya existe')
k('errAgeRange', 'Age must be between {min} and {max} years',
  'La edad debe estar entre {min} y {max} años', {'min': I, 'max': I})
# app errors
k('errorDuplicate', 'That name is already in use.',
  'Ese nombre ya está en uso.')
k('errorInvalidData', 'Some values are out of the allowed range.',
  'Algunos valores están fuera del rango permitido.')
k('errorInUse', 'It has {count} logged sets.',
  'Tiene {count} series registradas.', {'count': I})
k('errorNotFound', 'That item no longer exists.', 'Ese elemento ya no existe.')
k('errorStorage', 'Could not access the local database.',
  'No se pudo acceder a la base de datos local.')
# enums
k('sexMale', 'Male', 'Hombre')
k('sexFemale', 'Female', 'Mujer')
k('sexUnspecified', 'Prefer not to say', 'Prefiero no decirlo')
k('levelBeginner', 'Beginner', 'Principiante')
k('levelIntermediate', 'Intermediate', 'Intermedio')
k('levelAdvanced', 'Advanced', 'Avanzado')
k('goalStrength', 'Get stronger', 'Ganar fuerza')
k('goalMuscleGain', 'Build muscle', 'Ganar músculo')
k('goalFatLoss', 'Lose fat', 'Perder grasa')
k('goalGeneralFitness', 'General fitness', 'Condición física general')
for key, en, es in [
    ('Chest', 'Chest', 'Pecho'), ('Back', 'Back', 'Espalda'),
    ('Shoulders', 'Shoulders', 'Hombros'), ('Biceps', 'Biceps', 'Bíceps'),
    ('Triceps', 'Triceps', 'Tríceps'), ('Legs', 'Legs', 'Piernas'),
    ('Glutes', 'Glutes', 'Glúteos'), ('Core', 'Core', 'Core / abdomen'),
    ('FullBody', 'Full body', 'Cuerpo completo'), ('Other', 'Other', 'Otro')]:
    k('muscle' + key, en, es)
k('muscleNone', 'No muscle group', 'Sin grupo muscular')
# onboarding / profile
k('onboardingTitle', 'Tell us about you', 'Cuéntanos sobre ti')
k('onboardingIntro',
  'Used to personalise your training. You can change it any time.',
  'Se usa para personalizar tu entrenamiento. Puedes cambiarlo cuando quieras.')
k('editProfile', 'Edit profile', 'Editar perfil')
k('birthDate', 'Birth date', 'Fecha de nacimiento')
k('chooseDate', 'Choose a date', 'Elige una fecha')
k('sex', 'Sex', 'Sexo')
k('height', 'Height', 'Estatura')
k('bodyWeight', 'Body weight', 'Peso corporal')
k('experience', 'Experience', 'Experiencia')
k('mainGoal', 'Main goal', 'Objetivo principal')
k('startTraining', 'Start training', 'Empezar a entrenar')
k('profileSaved', 'Profile saved', 'Perfil guardado')
k('ageAndBmi', '{age} years · BMI {bmi}', '{age} años · IMC {bmi}',
  {'age': I, 'bmi': T})
# routines
k('myRoutines', 'My routines', 'Mis rutinas')
k('archivedRoutines', 'Archived routines', 'Rutinas archivadas')
k('showArchived', 'Show archived', 'Ver archivadas')
k('routineFab', 'Routine', 'Rutina')
k('noRoutines', 'No routines yet. Create your first one, such as "Push day".',
  'Aún no tienes rutinas. Crea la primera, por ejemplo "Empuje".')
k('noArchivedRoutines', 'No archived routines.', 'No hay rutinas archivadas.')
k('createRoutine', 'Create routine', 'Crear rutina')
k('newRoutine', 'New routine', 'Nueva rutina')
k('editRoutine', 'Edit routine', 'Editar rutina')
k('exerciseCount',
  '{count, plural, =0{No exercises} =1{1 exercise} other{{count} exercises}}',
  '{count, plural, =0{Sin ejercicios} =1{1 ejercicio} other{{count} ejercicios}}',
  {'count': I})
k('routineCreated', 'Routine created', 'Rutina creada')
k('routineUpdated', 'Routine updated', 'Rutina actualizada')
k('routineArchived', 'Routine archived', 'Rutina archivada')
k('routineRestored', 'Routine restored', 'Rutina restaurada')
k('routineDeleted', 'Routine deleted', 'Rutina eliminada')
k('deleteTitle', 'Delete "{name}"?', '¿Eliminar "{name}"?', {'name': T})
k('deleteRoutineMessage',
  'The routine and its exercises are deleted for good.',
  'La rutina y sus ejercicios se eliminan definitivamente.')
k('deleteExerciseMessage', 'The exercise is deleted for good.',
  'El ejercicio se elimina definitivamente.')
k('inUseTitle', '"{name}" has history', '"{name}" tiene historial',
  {'name': T})
k('inUseMessage',
  'The database blocked the delete: {count} logged sets depend on it '
  '(referential integrity). Archive it to hide it and keep the history, '
  'or delete it together with all its sets.',
  'La base de datos bloqueó la eliminación: {count} series registradas '
  'dependen de este elemento (integridad referencial). Archívalo para '
  'ocultarlo y conservar el historial, o elimínalo junto con todas sus series.',
  {'count': I})
k('deleteEverything', 'Delete everything', 'Eliminar todo')
# routine detail / exercises
k('addExercise', 'Add exercise', 'Agregar ejercicio')
k('editExercise', 'Edit exercise', 'Editar ejercicio')
k('noExercises', 'This routine has no exercises yet.',
  'Esta rutina todavía no tiene ejercicios.')
k('noArchivedExercises', 'No archived exercises.', 'No hay ejercicios archivados.')
k('archivedExercises', 'Archived exercises', 'Ejercicios archivados')
k('startWorkout', "Start today's workout", 'Empezar el entrenamiento de hoy')
k('progressTooltip', 'Progress', 'Progreso')
k('moreOptions', 'More options', 'Más opciones')
k('exerciseNameHint', 'Name, e.g. Bench press',
  'Nombre, p. ej. Press de banca')
k('muscleGroupOptional', 'Muscle group (optional)',
  'Grupo muscular (opcional)')
k('targetSets', 'Target sets', 'Series objetivo')
k('targetReps', 'Target reps', 'Repeticiones objetivo')
k('targetLabel', '{sets} × {reps}', '{sets} × {reps}',
  {'sets': I, 'reps': I})
k('targetSetsOnly', '{sets} sets', '{sets} series', {'sets': I})
k('targetRepsOnly', '{reps} reps', '{reps} reps', {'reps': I})
k('exerciseAdded', 'Exercise added', 'Ejercicio agregado')
k('exerciseUpdated', 'Exercise updated', 'Ejercicio actualizado')
k('exerciseArchived', 'Exercise archived', 'Ejercicio archivado')
k('exerciseRestored', 'Exercise restored', 'Ejercicio restaurado')
k('exerciseDeleted', 'Exercise deleted', 'Ejercicio eliminado')
# workout
k('workoutOf', 'Workout of {date}', 'Entrenamiento del {date}', {'date': T})
k('weight', 'Weight', 'Peso')
k('reps', 'Reps', 'Reps')
k('logSet', 'Log set', 'Registrar serie')
k('setLogged', 'Set {number} logged', 'Serie {number} registrada',
  {'number': I})
k('setDeleted', 'Set {number} deleted', 'Serie {number} eliminada',
  {'number': I})
k('setUpdated', 'Set updated', 'Serie actualizada')
k('editSet', 'Edit set {number}', 'Editar serie {number}', {'number': I})
k('deleteSet', 'Delete set {number}', 'Eliminar serie {number}',
  {'number': I})
k('noExercisesWorkout', 'Add exercises to this routine first.',
  'Primero agrega ejercicios a esta rutina.')
k('targetPrefix', 'Target: {target}', 'Objetivo: {target}', {'target': T})
# progress
k('bestOneRepMax', 'Best estimated 1RM', 'Mejor 1RM estimado')
k('changeSinceFirst', 'Change since first day', 'Cambio desde el primer día')
k('trainingDays', 'Training days', 'Días entrenados')
k('oneRepMaxPerDay', 'Estimated 1-rep max per day', '1RM estimado por día')
k('epleyNote', 'Estimate uses the Epley formula: weight × (1 + reps / 30).',
  'Se estima con la fórmula de Epley: peso × (1 + reps / 30).')
k('history', 'History', 'Historial')
k('date', 'Date', 'Fecha')
k('topSet', 'Top set', 'Serie más pesada')
k('estimated1rm', 'Est. 1RM', '1RM est.')
k('volume', 'Volume', 'Volumen')
k('noSetsForExercise', 'No sets logged for this exercise yet.',
  'Aún no hay series de este ejercicio.')
# filters
k('period', 'Period', 'Periodo')
k('last7Days', 'Last 7 days', 'Últimos 7 días')
k('last30Days', 'Last 30 days', 'Últimos 30 días')
k('last90Days', 'Last 90 days', 'Últimos 90 días')
k('lastYear', 'Last 12 months', 'Últimos 12 meses')
k('allTime', 'All time', 'Todo el historial')
k('customRange', 'Custom range…', 'Rango personalizado…')
k('routine', 'Routine', 'Rutina')
k('allRoutines', 'All routines', 'Todas las rutinas')
k('exercise', 'Exercise', 'Ejercicio')
k('allExercises', 'All exercises', 'Todos los ejercicios')
k('muscleGroup', 'Muscle group', 'Grupo muscular')
k('allMuscleGroups', 'All muscle groups', 'Todos los grupos')
k('filters', 'Filters', 'Filtros')
k('archivedTag', 'archived', 'archivado')
# statistics
k('statsSets', 'Sets', 'Series')
k('statsReps', 'Reps', 'Repeticiones')
k('statsVolume', 'Total volume', 'Volumen total')
k('statsAvgVolume', 'Avg volume / session', 'Volumen prom. / sesión')
k('statsAvgSets', 'Avg sets / session', 'Series prom. / sesión')
k('statsStreak', 'Week streak', 'Racha semanal')
k('statsWeeks', '{count, plural, =1{1 week} other{{count} weeks}}',
  '{count, plural, =1{1 semana} other{{count} semanas}}', {'count': I})
k('chartOverTime', 'Progress over time', 'Progreso en el tiempo')
k('metric', 'Metric', 'Métrica')
k('groupBy', 'Group by', 'Agrupar por')
k('groupDay', 'Day', 'Día')
k('groupWeek', 'Week', 'Semana')
k('groupMonth', 'Month', 'Mes')
k('chartOneRepMax', 'Estimated 1RM progress', 'Progreso del 1RM estimado')
k('chooseExercise', 'Choose an exercise', 'Elige un ejercicio')
k('chartMuscleGroups', 'Distribution by muscle group',
  'Distribución por grupo muscular')
k('chartWeekdays', 'Training days by weekday',
  'Días entrenados por día de la semana')
k('chartTopExercises', 'Top exercises', 'Ejercicios destacados')
k('rankBy', 'Rank by', 'Clasificar por')
k('rankOneRepMax', 'Best 1RM', 'Mejor 1RM')
k('topN', 'Top {count}', 'Top {count}', {'count': I})
k('noData',
  'No sets in this selection. Log a workout or load the sample data in Settings.',
  'No hay series en esta selección. Registra un entrenamiento o carga los '
  'datos de ejemplo en Ajustes.')
k('noDataExercise', 'No sets of this exercise in the period.',
  'No hay series de este ejercicio en el periodo.')
# reports
k('reportType', 'Report', 'Reporte')
k('reportSetLog', 'Set log', 'Registro de series')
k('reportByExercise', 'Summary by exercise', 'Resumen por ejercicio')
k('reportByPeriod', 'Summary by period', 'Resumen por periodo')
k('reportRecords', 'Personal records', 'Récords personales')
k('reportSetLogInfo', 'Every logged set, one row each.',
  'Cada serie registrada, una por fila.')
k('reportByExerciseInfo',
  'Days, sets, reps, volume and best lifts per exercise.',
  'Días, series, reps, volumen y mejores marcas por ejercicio.')
k('reportByPeriodInfo', 'Your training grouped by day, week or month.',
  'Tu entrenamiento agrupado por día, semana o mes.')
k('reportRecordsInfo',
  'Heaviest weight and best estimated 1RM per exercise, with dates.',
  'Peso máximo y mejor 1RM estimado por ejercicio, con fechas.')
k('show', 'Show', 'Mostrar')
k('order', 'Order', 'Orden')
k('sortBy', 'Sort by', 'Ordenar por')
k('ascending', 'Ascending', 'Ascendente')
k('descending', 'Descending', 'Descendente')
k('rowCount', '{count, plural, =1{1 row} other{{count} rows}}',
  '{count, plural, =1{1 fila} other{{count} filas}}', {'count': I})
k('total', 'Total', 'Total')
k('copyCsv', 'Copy as CSV', 'Copiar como CSV')
k('csvCopied', 'Report copied as CSV. Paste it into Excel or Google Sheets.',
  'Reporte copiado como CSV. Pégalo en Excel o Google Sheets.')
k('colDate', 'Date', 'Fecha')
k('colPeriod', 'Period', 'Periodo')
k('colRoutine', 'Routine', 'Rutina')
k('colExercise', 'Exercise', 'Ejercicio')
k('colMuscleGroup', 'Muscle group', 'Grupo muscular')
k('colSetNumber', 'Set', 'Serie')
k('colWeight', 'Weight', 'Peso')
k('colReps', 'Reps', 'Reps')
k('colVolume', 'Volume', 'Volumen')
k('colSets', 'Sets', 'Series')
k('colDays', 'Days', 'Días')
k('colTopWeight', 'Top weight', 'Peso máximo')
k('colTopWeightDate', 'Top weight date', 'Fecha peso máx.')
k('colBestOneRepMax', 'Best est. 1RM', 'Mejor 1RM est.')
k('colBestOneRepMaxDate', '1RM date', 'Fecha 1RM')
k('weekOf', 'Week of {date}', 'Semana del {date}', {'date': T})
# settings
k('profileSection', 'Profile', 'Perfil')
k('appearance', 'Appearance', 'Apariencia')
k('language', 'Language', 'Idioma')
k('languageSystem', 'Automatic', 'Automático')
k('theme', 'Theme', 'Tema')
k('themeSystem', 'System', 'Sistema')
k('themeLight', 'Light', 'Claro')
k('themeDark', 'Dark', 'Oscuro')
k('accentColor', 'Accent color', 'Color de acento')
k('weightUnit', 'Weight unit', 'Unidad de peso')
k('databaseSection', 'Local database (SQLite)', 'Base de datos local (SQLite)')
k('databaseInfo', 'Everything is stored on this device in related tables.',
  'Todo se guarda en este dispositivo en tablas relacionadas.')
k('tableRows', '{count, plural, =1{1 row} other{{count} rows}}',
  '{count, plural, =1{1 fila} other{{count} filas}}', {'count': I})
k('tableProfile', 'profile — your profile', 'profile — tu perfil')
k('tableRoutines', 'routines — training plans',
  'routines — rutinas de entrenamiento')
k('tableExercises', 'exercises — exercises of each routine',
  'exercises — ejercicios de cada rutina')
k('tableSets', 'workout_sets — every set lifted',
  'workout_sets — cada serie realizada')
k('loadSampleData', 'Load sample data', 'Cargar datos de ejemplo')
k('loadSampleDataInfo',
  'Adds 3 routines and 8 weeks of workouts to try the statistics and reports.',
  'Agrega 3 rutinas y 8 semanas de entrenamientos para probar estadísticas '
  'y reportes.')
k('sampleDataLoaded', 'Sample data loaded', 'Datos de ejemplo cargados')
k('deleteAllData', 'Delete all data', 'Borrar todos los datos')
k('deleteAllDataMessage',
  'Every routine, exercise, set, your profile and your training data are '
  'deleted from this device. This cannot be undone.',
  'Se borran de este dispositivo todas las rutinas, ejercicios, series, tu '
  'perfil y tus datos de entrenamiento. No se puede deshacer.')
k('about', 'About', 'Acerca de')
k('aboutText',
  'Personal gym tracker. Works offline; your data never leaves this device.',
  'Registro personal de gimnasio. Funciona sin internet; tus datos nunca '
  'salen de este dispositivo.')

# training profile (user data for the AI features)
k('trainingProfile', 'Training profile', 'Perfil de entrenamiento')
k('tpIntro',
  'A few questions so the app can tailor your plan. It takes about two minutes.',
  'Unas preguntas para que la app adapte tu plan. Toma unos dos minutos.')
k('later', 'Later', 'Más tarde')
k('next', 'Next', 'Siguiente')
k('back', 'Back', 'Atrás')
k('finish', 'Finish', 'Terminar')
k('stepOf', 'Step {step} of {total}', 'Paso {step} de {total}',
  {'step': I, 'total': I})
k('tpStepLifestyle', 'Your day', 'Tu día')
k('tpStepLifestyleInfo',
  'Work, sleep and everyday movement change how much training you can recover from.',
  'El trabajo, el sueño y el movimiento diario cambian cuánto entrenamiento puedes recuperar.')
k('tpStepAvailability', 'Your time', 'Tu tiempo')
k('tpStepAvailabilityInfo', 'Choose the days you can train and how long you have.',
  'Elige los días que puedes entrenar y cuánto tiempo tienes.')
k('tpStepHealth', 'Experience and health', 'Experiencia y salud')
k('tpStepHealthInfo', 'So the plan matches your level and protects what hurts.',
  'Para que el plan se ajuste a tu nivel y cuide lo que te duele.')
k('tpStepStrength', 'Your strength', 'Tu fuerza')
k('workSchedule', 'Work schedule', 'Horario de trabajo')
k('scheduleDay', 'Daytime', 'De día')
k('scheduleNight', 'Night shift', 'Turno noche')
k('scheduleRotating', 'Rotating shifts', 'Turnos rotativos')
k('scheduleFlexible', 'Flexible', 'Flexible')
k('scheduleNone', "I don't work", 'No trabajo')
k('occupationActivity', 'At work you are mostly…', 'En el trabajo pasas la mayor parte del tiempo…')
k('occupationSedentary', 'Sitting', 'Sentado')
k('occupationStanding', 'Standing or walking', 'De pie o caminando')
k('occupationPhysical', 'Doing physical work', 'Haciendo trabajo físico')
k('workHours', 'Work or study hours per week', 'Horas de trabajo o estudio por semana')
k('hoursPerWeek', '{count} h / week', '{count} h / semana', {'count': I})
k('sleepHours', 'Sleep per night', 'Sueño por noche')
k('hoursValue', '{value} h', '{value} h', {'value': T})
k('dailySteps', 'Steps per day (average)', 'Pasos por día (promedio)')
k('dailyStepsHint', "Not sure? Your phone's health app shows it.",
  '¿No lo sabes? La app de salud de tu teléfono lo muestra.')
k('stepsValue', '{value} steps', '{value} pasos', {'value': T})
k('availableDays', 'Days you can train', 'Días que puedes entrenar')
k('errPickDay', 'Choose at least one day', 'Elige al menos un día')
k('sessionLength', 'Time per session', 'Tiempo por sesión')
k('minutesValue', '{count} min', '{count} min', {'count': I})
k('weeklySummary',
  '{days, plural, =1{1 day} other{{days} days}} · {minutes} min per week',
  '{days, plural, =1{1 día} other{{days} días}} · {minutes} min por semana',
  {'days': I, 'minutes': I})
k('levelBeginnerInfo', 'New to the gym, or under 6 months of regular training',
  'Nuevo en el gimnasio, o menos de 6 meses entrenando con regularidad')
k('levelIntermediateInfo', '6 months to 2 years of regular training',
  'De 6 meses a 2 años entrenando con regularidad')
k('levelAdvancedInfo', 'Over 2 years, you know your lifts well',
  'Más de 2 años, conoces bien tus levantamientos')
k('injuries', 'Injuries or pain', 'Lesiones o dolores')
k('injuriesInfo', 'Select any area that hurts or limits you. Leave empty if none.',
  'Marca las zonas que te duelen o limitan. Déjalo vacío si no tienes.')
k('severity', 'Severity', 'Gravedad')
k('severityMild', 'Mild', 'Leve')
k('severityModerate', 'Moderate', 'Moderada')
k('severitySevere', 'Severe', 'Grave')
k('injuryNotes', 'Notes (optional)', 'Notas (opcional)')
for key, en, es in [
    ('Neck', 'Neck', 'Cuello'), ('Shoulder', 'Shoulder', 'Hombro'),
    ('Elbow', 'Elbow', 'Codo'), ('Wrist', 'Wrist', 'Muñeca'),
    ('UpperBack', 'Upper back', 'Espalda alta'),
    ('LowerBack', 'Lower back', 'Espalda baja'), ('Hip', 'Hip', 'Cadera'),
    ('Knee', 'Knee', 'Rodilla'), ('Ankle', 'Ankle', 'Tobillo'),
    ('Other', 'Other', 'Otra zona')]:
    k('area' + key, en, es)
k('activities', 'Sports and cardio you enjoy', 'Deportes y cardio que te gustan')
k('activitiesInfo', 'Optional. Used to suggest cardio you will actually do.',
  'Opcional. Sirve para sugerirte cardio que de verdad harás.')
k('kindCardio', 'Cardio', 'Cardio')
k('kindSport', 'Sports', 'Deportes')
for key, en, es in [
    ('Walking', 'Walking', 'Caminar'), ('Running', 'Running', 'Correr'),
    ('Cycling', 'Cycling', 'Ciclismo'), ('Swimming', 'Swimming', 'Natación'),
    ('Rowing', 'Rowing', 'Remo'), ('Elliptical', 'Elliptical', 'Elíptica'),
    ('JumpRope', 'Jump rope', 'Saltar la cuerda'),
    ('Hiking', 'Hiking', 'Senderismo'), ('Football', 'Football', 'Fútbol'),
    ('Basketball', 'Basketball', 'Básquet'),
    ('Volleyball', 'Volleyball', 'Vóley'), ('Tennis', 'Tennis', 'Tenis'),
    ('MartialArts', 'Martial arts', 'Artes marciales'),
    ('Dancing', 'Dancing', 'Baile'), ('Yoga', 'Yoga', 'Yoga')]:
    k('activity' + key, en, es)
for key, en, es in [
    ('Squat', 'Squat', 'Sentadilla'),
    ('BenchPress', 'Bench press', 'Press de banca'),
    ('Deadlift', 'Deadlift', 'Peso muerto'),
    ('OverheadPress', 'Overhead press', 'Press militar'),
    ('BarbellRow', 'Barbell row', 'Remo con barra'),
    ('GobletSquat', 'Goblet squat', 'Sentadilla goblet'),
    ('DumbbellBenchPress', 'Dumbbell bench press', 'Press de banca con mancuernas'),
    ('DumbbellRomanianDeadlift', 'Dumbbell Romanian deadlift',
     'Peso muerto rumano con mancuernas'),
    ('DumbbellShoulderPress', 'Dumbbell shoulder press',
     'Press de hombros con mancuernas'),
    ('DumbbellRow', 'One-arm dumbbell row', 'Remo con mancuerna a una mano')]:
    k('movement' + key, en, es)
k('strengthLiftsInfo',
  'Enter a recent working set for the lifts you do: a weight and the reps you can do with good form. Skip the ones you don\'t do.',
  'Ingresa una serie de trabajo reciente de los levantamientos que haces: un peso y las repeticiones que logras con buena técnica. Omite los que no haces.')
k('errAtLeastOneLift', 'Fill in at least one movement', 'Completa al menos un movimiento')
k('errFillBoth', 'Enter both weight and reps', 'Ingresa peso y repeticiones')
k('estimatedOneRepMax', 'Est. 1RM {value}', '1RM est. {value}', {'value': T})
k('accessoriesInfo',
  'Accessory exercises will start at a moderate-light weight. You can mark them as too light or too heavy later.',
  'Los ejercicios accesorios empezarán con un peso medio-bajo. Luego podrás marcarlos como muy livianos o muy pesados.')
k('calibrationTitle', 'Calibration session', 'Sesión de calibración')
k('calibrationIntro',
  'Instead of guessing your strength, your first session is a light test of five movements. For each one: warm up, pick a weight that feels easy, do {reps} slow reps and tell us how many more you could have done.',
  'En lugar de adivinar tu fuerza, tu primera sesión es una prueba ligera de cinco movimientos. En cada uno: calienta, elige un peso que se sienta fácil, haz {reps} repeticiones lentas y dinos cuántas más podrías haber hecho.',
  {'reps': I})
k('calibrationSafety', 'Never test your maximum. Stop if anything hurts.',
  'Nunca pruebes tu máximo. Detente si algo te duele.')
k('calibrationPlan', 'Plan my calibration session', 'Planificar mi sesión de calibración')
k('calibrationRecord', 'Record calibration', 'Registrar calibración')
k('calibrationRecordInfo',
  'Fill in what you did. Skip a movement if you could not do it.',
  'Anota lo que hiciste. Omite un movimiento si no pudiste hacerlo.')
k('perDumbbell', 'per dumbbell', 'por mancuerna')
k('rirQuestion', 'How many more reps could you have done?',
  '¿Cuántas repeticiones más podrías haber hecho?')
k('rirTooClose', 'That was close to your limit. The plan will start lighter.',
  'Eso estuvo cerca de tu límite. El plan empezará más liviano.')
k('calibrationSaved', 'Calibration saved: your strength baseline is ready.',
  'Calibración guardada: tu base de fuerza está lista.')
k('calibrationDone', 'Calibrated on {date}', 'Calibrado el {date}', {'date': T})
k('tpBannerTitle', 'Complete your training profile', 'Completa tu perfil de entrenamiento')
k('tpBannerText',
  'Two minutes of questions so the app can classify you and predict your progress.',
  'Dos minutos de preguntas para que la app te clasifique y prediga tu progreso.')
k('start', 'Start', 'Empezar')
k('calibrationBannerTitle', 'Calibration pending', 'Calibración pendiente')
k('calibrationBannerText', 'Do the light test session, then record how it went.',
  'Haz la sesión de prueba ligera y luego registra cómo te fue.')
k('record', 'Record', 'Registrar')
k('tpNotAnswered', 'Not completed yet', 'Aún sin completar')
k('tpSaved', 'Training profile saved', 'Perfil de entrenamiento guardado')
k('injuryCount', '{count, plural, =0{No injuries} =1{1 injury} other{{count} injuries}}',
  '{count, plural, =0{Sin lesiones} =1{1 lesión} other{{count} lesiones}}', {'count': I})

en = {'@@locale': 'en'}
es = {'@@locale': 'es'}
for key, (e, s, ph) in S.items():
    en[key] = e
    es[key] = s
    if ph:
        en['@' + key] = {'placeholders': ph}
for name, data in (('app_en.arb', en), ('app_es.arb', es)):
    with open('lib/l10n/' + name, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write('\n')
print(len(S), 'texts')
