from rest_framework import viewsets, status, generics
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework_simplejwt.views import TokenObtainPairView
from django.db.models import Sum, Count, Max, Avg, Q, F
from django.utils import timezone
from datetime import timedelta, datetime
from decimal import Decimal

from .models import (
    User, MuscleGroup, ExerciseCategory, Exercise,
    WorkoutSession, ExerciseLog, SetLog, PersonalRecord
)
from .serializers import (
    UserRegistrationSerializer, UserSerializer, UserUpdateSerializer,
    MuscleGroupSerializer, ExerciseCategorySerializer, ExerciseSerializer,
    WorkoutSessionSerializer, WorkoutSessionCreateSerializer, 
    WorkoutSessionUpdateSerializer, ExerciseLogSerializer, SetLogSerializer,
    PersonalRecordSerializer, WorkoutStatsSerializer, ExerciseProgressSerializer
)
from .permissions import IsOwnerOrAdmin, IsAdminOrReadOnly, IsAdmin, CanCreateExercise


class UserRegistrationView(generics.CreateAPIView):
    """
    Vista para registrar nuevos usuarios
    """
    queryset = User.objects.all()
    permission_classes = [AllowAny]
    serializer_class = UserRegistrationSerializer


class UserProfileView(generics.RetrieveUpdateAPIView):
    """
    Vista para ver y actualizar el perfil del usuario actual
    """
    permission_classes = [IsAuthenticated]
    
    def get_object(self):
        return self.request.user
    
    def get_serializer_class(self):
        if self.request.method == 'GET':
            return UserSerializer
        return UserUpdateSerializer


class MuscleGroupViewSet(viewsets.ModelViewSet):
    """
    ViewSet para grupos musculares
    Solo administradores pueden crear/editar
    """
    queryset = MuscleGroup.objects.all()
    serializer_class = MuscleGroupSerializer
    permission_classes = [IsAuthenticated, IsAdminOrReadOnly]


class ExerciseCategoryViewSet(viewsets.ModelViewSet):
    """
    ViewSet para categorías de ejercicios
    Solo administradores pueden crear/editar
    """
    queryset = ExerciseCategory.objects.all()
    serializer_class = ExerciseCategorySerializer
    permission_classes = [IsAuthenticated, IsAdminOrReadOnly]


class ExerciseViewSet(viewsets.ModelViewSet):
    """
    ViewSet para ejercicios (globales y personalizados)
    """
    serializer_class = ExerciseSerializer
    permission_classes = [IsAuthenticated, CanCreateExercise]
    
    def get_queryset(self):
        """
        Retorna ejercicios globales y los personalizados del usuario
        """
        user = self.request.user
        return Exercise.objects.filter(
            Q(is_global=True) | Q(created_by=user)
        ).select_related('category', 'created_by').prefetch_related('muscle_groups')
    
    def perform_create(self, serializer):
        """
        Asigna el usuario actual como creador
        """
        serializer.save(created_by=self.request.user, is_global=False)
    
    def perform_destroy(self, instance):
        """
        Solo permite eliminar si es el creador o es administrador
        """
        if instance.is_global and self.request.user.role != 'admin':
            return Response(
                {"error": "No puedes eliminar ejercicios globales"},
                status=status.HTTP_403_FORBIDDEN
            )
        
        if not instance.is_global and instance.created_by != self.request.user:
            return Response(
                {"error": "No puedes eliminar este ejercicio"},
                status=status.HTTP_403_FORBIDDEN
            )
        
        instance.delete()
    
    @action(detail=False, methods=['get'])
    def global_exercises(self, request):
        """
        Endpoint para obtener solo ejercicios globales
        """
        exercises = Exercise.objects.filter(is_global=True)
        serializer = self.get_serializer(exercises, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def my_exercises(self, request):
        """
        Endpoint para obtener ejercicios personalizados del usuario
        """
        exercises = Exercise.objects.filter(created_by=request.user)
        serializer = self.get_serializer(exercises, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['get'])
    def stats(self, request, pk=None):
        """
        Estadísticas de un ejercicio específico
        """
        exercise = self.get_object()
        user = request.user
        
        exercise_logs = ExerciseLog.objects.filter(
            exercise=exercise,
            workout_session__user=user
        ).select_related('workout_session')
        
        total_sessions = exercise_logs.count()
        
        if total_sessions == 0:
            return Response({
                "exercise_name": exercise.name,
                "total_sessions": 0,
                "message": "No hay sesiones registradas para este ejercicio"
            })
        
        # Obtener todos los sets
        all_sets = SetLog.objects.filter(
            exercise_log__in=exercise_logs
        )
        
        total_sets = all_sets.count()
        total_volume = sum(
            float(s.weight * s.reps) if s.weight and s.reps else 0 
            for s in all_sets
        )
        
        max_weight_set = all_sets.filter(
            weight__isnull=False
        ).order_by('-weight').first()
        
        # Calcular 1RM máximo
        max_1rm = Decimal('0')
        for log in exercise_logs:
            estimated = log.calculate_estimated_1rm()
            if estimated > max_1rm:
                max_1rm = estimated
        
        return Response({
            "exercise_name": exercise.name,
            "total_sessions": total_sessions,
            "total_sets": total_sets,
            "total_volume": total_volume,
            "max_weight": float(max_weight_set.weight) if max_weight_set else None,
            "estimated_max_1rm": float(max_1rm),
        })


class WorkoutSessionViewSet(viewsets.ModelViewSet):
    """
    ViewSet para sesiones de entrenamiento
    """
    permission_classes = [IsAuthenticated, IsOwnerOrAdmin]
    
    def get_queryset(self):
        """
        Filtra sesiones por usuario actual o todas si es admin
        """
        user = self.request.user
        if user.role == 'admin':
            return WorkoutSession.objects.all()
        return WorkoutSession.objects.filter(user=user).prefetch_related(
            'exercise_logs__sets',
            'exercise_logs__exercise'
        )
    
    def get_serializer_class(self):
        if self.action == 'create':
            return WorkoutSessionCreateSerializer
        elif self.action in ['update', 'partial_update']:
            return WorkoutSessionUpdateSerializer
        return WorkoutSessionSerializer
    
    def perform_create(self, serializer):
        """
        Crea la sesión y detecta récords personales
        """
        workout_session = serializer.save()
        self._check_personal_records(workout_session)
    
    def _check_personal_records(self, workout_session):
        """
        Verifica y crea récords personales automáticamente
        """
        user = workout_session.user
        
        for exercise_log in workout_session.exercise_logs.all():
            exercise = exercise_log.exercise
            
            # Verificar récord de 1RM estimado
            estimated_1rm = exercise_log.calculate_estimated_1rm()
            if estimated_1rm > 0:
                pr, created = PersonalRecord.objects.get_or_create(
                    user=user,
                    exercise=exercise,
                    record_type='estimated_1rm',
                    defaults={
                        'value': estimated_1rm,
                        'achieved_date': workout_session.date,
                        'exercise_log': exercise_log
                    }
                )
                if not created and estimated_1rm > pr.value:
                    pr.value = estimated_1rm
                    pr.achieved_date = workout_session.date
                    pr.exercise_log = exercise_log
                    pr.save()
            
            # Verificar récord de volumen
            volume = exercise_log.calculate_volume()
            if volume > 0:
                pr, created = PersonalRecord.objects.get_or_create(
                    user=user,
                    exercise=exercise,
                    record_type='max_volume',
                    defaults={
                        'value': volume,
                        'achieved_date': workout_session.date,
                        'exercise_log': exercise_log
                    }
                )
                if not created and volume > pr.value:
                    pr.value = volume
                    pr.achieved_date = workout_session.date
                    pr.exercise_log = exercise_log
                    pr.save()
            
            # Verificar récord de peso máximo
            for set_log in exercise_log.sets.all():
                if set_log.weight:
                    pr, created = PersonalRecord.objects.get_or_create(
                        user=user,
                        exercise=exercise,
                        record_type='max_weight',
                        defaults={
                            'value': set_log.weight,
                            'achieved_date': workout_session.date,
                            'set_log': set_log,
                            'exercise_log': exercise_log
                        }
                    )
                    if not created and set_log.weight > pr.value:
                        pr.value = set_log.weight
                        pr.achieved_date = workout_session.date
                        pr.set_log = set_log
                        pr.exercise_log = exercise_log
                        pr.save()
                
                # Verificar récord de repeticiones máximas
                if set_log.reps:
                    pr, created = PersonalRecord.objects.get_or_create(
                        user=user,
                        exercise=exercise,
                        record_type='max_reps',
                        defaults={
                            'value': set_log.reps,
                            'achieved_date': workout_session.date,
                            'set_log': set_log,
                            'exercise_log': exercise_log
                        }
                    )
                    if not created and set_log.reps > pr.value:
                        pr.value = set_log.reps
                        pr.achieved_date = workout_session.date
                        pr.set_log = set_log
                        pr.exercise_log = exercise_log
                        pr.save()
    
    @action(detail=False, methods=['get'])
    def recent(self, request):
        """
        Obtiene las sesiones más recientes (últimos 30 días)
        """
        thirty_days_ago = timezone.now().date() - timedelta(days=30)
        sessions = self.get_queryset().filter(date__gte=thirty_days_ago)
        serializer = self.get_serializer(sessions, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['post'])
    def recalculate_volume(self, request, pk=None):
        """
        Recalcula el volumen total de una sesión
        """
        session = self.get_object()
        session.calculate_total_volume()
        session.save()
        serializer = self.get_serializer(session)
        return Response(serializer.data)


class PersonalRecordViewSet(viewsets.ReadOnlyModelViewSet):
    """
    ViewSet para récords personales (solo lectura, se crean automáticamente)
    """
    serializer_class = PersonalRecordSerializer
    permission_classes = [IsAuthenticated, IsOwnerOrAdmin]
    
    def get_queryset(self):
        user = self.request.user
        if user.role == 'admin':
            return PersonalRecord.objects.all()
        return PersonalRecord.objects.filter(user=user).select_related(
            'exercise', 'set_log', 'exercise_log'
        )
    
    @action(detail=False, methods=['get'])
    def by_exercise(self, request):
        """
        Obtiene récords agrupados por ejercicio
        """
        exercise_id = request.query_params.get('exercise_id')
        
        queryset = self.get_queryset()
        if exercise_id:
            queryset = queryset.filter(exercise_id=exercise_id)
        
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)


class DashboardView(generics.GenericAPIView):
    """
    Vista principal del dashboard con estadísticas generales
    """
    permission_classes = [IsAuthenticated]
    serializer_class = WorkoutStatsSerializer
    
    def get(self, request):
        user = request.user
        
        # Obtener rango de fechas (últimos 90 días por defecto)
        days = int(request.query_params.get('days', 90))
        start_date = timezone.now().date() - timedelta(days=days)
        
        sessions = WorkoutSession.objects.filter(
            user=user,
            date__gte=start_date
        )
        
        total_sessions = sessions.count()
        
        if total_sessions == 0:
            return Response({
                "total_sessions": 0,
                "message": "No hay sesiones registradas en este período"
            })
        
        # Estadísticas generales
        total_volume = sessions.aggregate(
            total=Sum('total_volume')
        )['total'] or Decimal('0')
        
        total_exercises = ExerciseLog.objects.filter(
            workout_session__in=sessions
        ).count()
        
        total_sets = SetLog.objects.filter(
            exercise_log__workout_session__in=sessions
        ).count()
        
        avg_volume = total_volume / total_sessions if total_sessions > 0 else Decimal('0')
        
        # Ejercicio más entrenado
        most_trained = ExerciseLog.objects.filter(
            workout_session__in=sessions
        ).values('exercise__name').annotate(
            count=Count('id')
        ).order_by('-count').first()
        
        most_trained_exercise = most_trained['exercise__name'] if most_trained else "N/A"
        
        # Récords personales
        pr_count = PersonalRecord.objects.filter(
            user=user,
            achieved_date__gte=start_date
        ).count()
        
        stats = {
            "total_sessions": total_sessions,
            "total_volume": float(total_volume),
            "total_exercises": total_exercises,
            "total_sets": total_sets,
            "average_volume_per_session": float(avg_volume),
            "most_trained_exercise": most_trained_exercise,
            "personal_records_count": pr_count,
        }
        
        serializer = self.get_serializer(data=stats)
        serializer.is_valid()
        
        return Response(serializer.data)


class ExerciseProgressView(generics.GenericAPIView):
    """
    Vista para obtener el progreso de un ejercicio específico a lo largo del tiempo
    """
    permission_classes = [IsAuthenticated]
    serializer_class = ExerciseProgressSerializer
    
    def get(self, request, exercise_id):
        user = request.user
        
        # Validar que el ejercicio existe y el usuario tiene acceso
        try:
            exercise = Exercise.objects.get(
                Q(id=exercise_id) & 
                (Q(is_global=True) | Q(created_by=user))
            )
        except Exercise.DoesNotExist:
            return Response(
                {"error": "Ejercicio no encontrado"},
                status=status.HTTP_404_NOT_FOUND
            )
        
        # Obtener rango de fechas
        days = int(request.query_params.get('days', 180))
        start_date = timezone.now().date() - timedelta(days=days)
        
        # Obtener ejercicios del usuario
        exercise_logs = ExerciseLog.objects.filter(
            exercise=exercise,
            workout_session__user=user,
            workout_session__date__gte=start_date
        ).select_related('workout_session').prefetch_related('sets')
        
        # Agrupar por fecha
        progress_data = {}
        
        for log in exercise_logs:
            date = log.workout_session.date
            
            if date not in progress_data:
                progress_data[date] = {
                    'date': date,
                    'max_weight': Decimal('0'),
                    'total_volume': Decimal('0'),
                    'total_sets': 0,
                    'total_reps': 0,
                    'estimated_1rm': Decimal('0')
                }
            
            # Calcular métricas
            for set_log in log.sets.all():
                if set_log.weight:
                    progress_data[date]['max_weight'] = max(
                        progress_data[date]['max_weight'],
                        set_log.weight
                    )
                
                if set_log.weight and set_log.reps:
                    progress_data[date]['total_volume'] += set_log.weight * set_log.reps
                    progress_data[date]['total_reps'] += set_log.reps
                
                progress_data[date]['total_sets'] += 1
            
            # 1RM estimado
            log_1rm = log.calculate_estimated_1rm()
            progress_data[date]['estimated_1rm'] = max(
                progress_data[date]['estimated_1rm'],
                log_1rm
            )
        
        # Convertir a lista y ordenar por fecha
        progress_list = sorted(progress_data.values(), key=lambda x: x['date'])
        
        serializer = self.get_serializer(progress_list, many=True)
        return Response({
            "exercise_name": exercise.name,
            "exercise_id": exercise.id,
            "progress": serializer.data
        })

