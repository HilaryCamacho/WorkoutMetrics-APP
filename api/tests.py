from rest_framework.test import APITestCase
from rest_framework import status
from django.contrib.auth import get_user_model
from .models import Exercise, ExerciseCategory, MuscleGroup

User = get_user_model()


class UserAuthenticationTests(APITestCase):
    """
    Tests para autenticación de usuarios
    """
    
    def test_user_registration(self):
        """
        Test de registro de usuario
        """
        data = {
            'username': 'testuser',
            'email': 'test@example.com',
            'password': 'TestPass123!',
            'password2': 'TestPass123!',
            'first_name': 'Test',
            'last_name': 'User',
            'preferred_unit': 'kg'
        }
        response = self.client.post('/api/auth/register/', data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(User.objects.count(), 1)
        self.assertEqual(User.objects.get().username, 'testuser')
    
    def test_user_login(self):
        """
        Test de inicio de sesión
        """
        user = User.objects.create_user(
            username='testuser',
            password='TestPass123!',
            email='test@example.com'
        )
        
        data = {
            'username': 'testuser',
            'password': 'TestPass123!'
        }
        response = self.client.post('/api/auth/login/', data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('access', response.data)
        self.assertIn('refresh', response.data)


class ExerciseTests(APITestCase):
    """
    Tests para ejercicios
    """
    
    def setUp(self):
        self.user = User.objects.create_user(
            username='athlete',
            password='TestPass123!',
            email='athlete@example.com',
            role='athlete'
        )
        self.client.force_authenticate(user=self.user)
        
        self.category = ExerciseCategory.objects.create(
            name='Fuerza'
        )
        self.muscle_group = MuscleGroup.objects.create(
            name='Pecho'
        )
    
    def test_create_custom_exercise(self):
        """
        Test de creación de ejercicio personalizado
        """
        data = {
            'name': 'Press Inclinado',
            'description': 'Press de banca inclinado',
            'category': self.category.id,
            'muscle_group_ids': [self.muscle_group.id]
        }
        response = self.client.post('/api/exercises/', data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Exercise.objects.count(), 1)
        self.assertEqual(Exercise.objects.get().created_by, self.user)
    
    def test_list_exercises(self):
        """
        Test de listado de ejercicios
        """
        Exercise.objects.create(
            name='Press de Banca',
            category=self.category,
            is_global=True
        )
        
        response = self.client.get('/api/exercises/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)


class WorkoutSessionTests(APITestCase):
    """
    Tests para sesiones de entrenamiento
    """
    
    def setUp(self):
        self.user = User.objects.create_user(
            username='athlete',
            password='TestPass123!',
            email='athlete@example.com'
        )
        self.client.force_authenticate(user=self.user)
        
        category = ExerciseCategory.objects.create(name='Fuerza')
        self.exercise = Exercise.objects.create(
            name='Press de Banca',
            category=category,
            is_global=True
        )
    
    def test_create_workout_session(self):
        """
        Test de creación de sesión de entrenamiento
        """
        data = {
            'date': '2024-01-15',
            'title': 'Día de Pecho',
            'notes': 'Buen entrenamiento',
            'duration_minutes': 60,
            'exercise_logs': [
                {
                    'exercise': self.exercise.id,
                    'order': 1,
                    'notes': '',
                    'sets': [
                        {'set_number': 1, 'reps': 10, 'weight': 100},
                        {'set_number': 2, 'reps': 8, 'weight': 110},
                        {'set_number': 3, 'reps': 6, 'weight': 120}
                    ]
                }
            ]
        }
        
        response = self.client.post('/api/workouts/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

