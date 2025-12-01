"""
Script para cargar datos iniciales en la base de datos
Ejecutar con: python manage.py shell < api/load_initial_data.py
"""

from api.models import (
    User, MuscleGroup, ExerciseCategory, Exercise
)

print("🚀 Cargando datos iniciales...")

# Crear usuario administrador si no existe
if not User.objects.filter(username='admin').exists():
    admin = User.objects.create_superuser(
        username='admin',
        email='admin@workoutmetrics.com',
        password='admin123',
        first_name='Admin',
        last_name='WorkoutMetrics',
        role='admin'
    )
    print("✅ Usuario administrador creado")
else:
    print("ℹ️  Usuario administrador ya existe")

# Crear grupos musculares
muscle_groups_data = [
    {'name': 'Pecho', 'description': 'Músculos pectorales'},
    {'name': 'Espalda', 'description': 'Músculos dorsales y lumbares'},
    {'name': 'Piernas', 'description': 'Cuádriceps, isquiotibiales, glúteos'},
    {'name': 'Hombros', 'description': 'Deltoides'},
    {'name': 'Brazos', 'description': 'Bíceps y tríceps'},
    {'name': 'Core', 'description': 'Abdomen y zona media'},
    {'name': 'Pantorrillas', 'description': 'Gemelos y sóleo'},
]

for data in muscle_groups_data:
    MuscleGroup.objects.get_or_create(
        name=data['name'],
        defaults={'description': data['description']}
    )
print(f"✅ {len(muscle_groups_data)} grupos musculares creados")

# Crear categorías de ejercicios
categories_data = [
    {'name': 'Fuerza', 'description': 'Ejercicios con peso y resistencia'},
    {'name': 'Cardio', 'description': 'Ejercicios cardiovasculares'},
    {'name': 'Calistenia', 'description': 'Ejercicios con peso corporal'},
    {'name': 'Flexibilidad', 'description': 'Estiramientos y movilidad'},
    {'name': 'Funcional', 'description': 'Ejercicios funcionales'},
]

for data in categories_data:
    ExerciseCategory.objects.get_or_create(
        name=data['name'],
        defaults={'description': data['description']}
    )
print(f"✅ {len(categories_data)} categorías creadas")

# Crear ejercicios globales
fuerza = ExerciseCategory.objects.get(name='Fuerza')
cardio = ExerciseCategory.objects.get(name='Cardio')
calistenia = ExerciseCategory.objects.get(name='Calistenia')

pecho = MuscleGroup.objects.get(name='Pecho')
espalda = MuscleGroup.objects.get(name='Espalda')
piernas = MuscleGroup.objects.get(name='Piernas')
hombros = MuscleGroup.objects.get(name='Hombros')
brazos = MuscleGroup.objects.get(name='Brazos')
core = MuscleGroup.objects.get(name='Core')

exercises_data = [
    # Ejercicios de Fuerza
    {
        'name': 'Press de Banca',
        'description': 'Ejercicio básico para pecho',
        'category': fuerza,
        'muscle_groups': [pecho, hombros, brazos]
    },
    {
        'name': 'Sentadilla',
        'description': 'Ejercicio fundamental para piernas',
        'category': fuerza,
        'muscle_groups': [piernas]
    },
    {
        'name': 'Peso Muerto',
        'description': 'Ejercicio compuesto para todo el cuerpo',
        'category': fuerza,
        'muscle_groups': [espalda, piernas]
    },
    {
        'name': 'Press Militar',
        'description': 'Ejercicio para hombros',
        'category': fuerza,
        'muscle_groups': [hombros, brazos]
    },
    {
        'name': 'Remo con Barra',
        'description': 'Ejercicio para espalda',
        'category': fuerza,
        'muscle_groups': [espalda, brazos]
    },
    {
        'name': 'Curl de Bíceps',
        'description': 'Ejercicio de aislamiento para bíceps',
        'category': fuerza,
        'muscle_groups': [brazos]
    },
    {
        'name': 'Press Francés',
        'description': 'Ejercicio para tríceps',
        'category': fuerza,
        'muscle_groups': [brazos]
    },
    {
        'name': 'Sentadilla Búlgara',
        'description': 'Ejercicio unilateral para piernas',
        'category': fuerza,
        'muscle_groups': [piernas]
    },
    # Ejercicios de Calistenia
    {
        'name': 'Dominadas',
        'description': 'Pull-ups con peso corporal',
        'category': calistenia,
        'muscle_groups': [espalda, brazos]
    },
    {
        'name': 'Flexiones',
        'description': 'Push-ups clásicos',
        'category': calistenia,
        'muscle_groups': [pecho, hombros, brazos]
    },
    {
        'name': 'Fondos en Paralelas',
        'description': 'Dips para pecho y tríceps',
        'category': calistenia,
        'muscle_groups': [pecho, brazos]
    },
    {
        'name': 'Plancha',
        'description': 'Ejercicio isométrico para core',
        'category': calistenia,
        'muscle_groups': [core]
    },
    # Ejercicios de Cardio
    {
        'name': 'Carrera',
        'description': 'Running en exterior o cinta',
        'category': cardio,
        'muscle_groups': [piernas]
    },
    {
        'name': 'Ciclismo',
        'description': 'Bicicleta estática o exterior',
        'category': cardio,
        'muscle_groups': [piernas]
    },
    {
        'name': 'Remo',
        'description': 'Máquina de remo',
        'category': cardio,
        'muscle_groups': [espalda, piernas]
    },
]

for data in exercises_data:
    muscle_groups = data.pop('muscle_groups')
    exercise, created = Exercise.objects.get_or_create(
        name=data['name'],
        is_global=True,
        defaults={
            'description': data['description'],
            'category': data['category'],
        }
    )
    if created:
        exercise.muscle_groups.set(muscle_groups)

print(f"✅ {len(exercises_data)} ejercicios globales creados")

print("\n🎉 Datos iniciales cargados exitosamente!")
print("\n📝 Credenciales del administrador:")
print("   Usuario: admin")
print("   Contraseña: admin123")
print("\n⚠️  Recuerda cambiar la contraseña del administrador en producción!")

