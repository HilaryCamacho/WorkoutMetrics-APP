from rest_framework import serializers
from django.contrib.auth.password_validation import validate_password
from django.db import transaction
from .models import (
    User, MuscleGroup, ExerciseCategory, Exercise,
    WorkoutSession, ExerciseLog, SetLog, PersonalRecord
)


class UserRegistrationSerializer(serializers.ModelSerializer):
    """
    Serializer para el registro de nuevos usuarios
    """
    password = serializers.CharField(
        write_only=True, 
        required=True, 
        validators=[validate_password]
    )
    password2 = serializers.CharField(write_only=True, required=True)
    
    class Meta:
        model = User
        fields = ['username', 'email', 'password', 'password2', 'first_name', 
                  'last_name', 'preferred_unit']
        extra_kwargs = {
            'first_name': {'required': True},
            'last_name': {'required': True},
            'email': {'required': True}
        }
    
    def validate(self, attrs):
        if attrs['password'] != attrs['password2']:
            raise serializers.ValidationError(
                {"password": "Las contraseñas no coinciden."}
            )
        return attrs
    
    def create(self, validated_data):
        validated_data.pop('password2')
        user = User.objects.create_user(**validated_data)
        return user


class UserSerializer(serializers.ModelSerializer):
    """
    Serializer para el perfil de usuario
    """
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name', 
                  'role', 'preferred_unit', 'created_at', 'updated_at']
        read_only_fields = ['id', 'role', 'created_at', 'updated_at']


class UserUpdateSerializer(serializers.ModelSerializer):
    """
    Serializer para actualizar el perfil
    """
    class Meta:
        model = User
        fields = ['email', 'first_name', 'last_name', 'preferred_unit']


class MuscleGroupSerializer(serializers.ModelSerializer):
    """
    Serializer para grupos musculares
    """
    class Meta:
        model = MuscleGroup
        fields = ['id', 'name', 'description', 'created_at']
        read_only_fields = ['id', 'created_at']


class ExerciseCategorySerializer(serializers.ModelSerializer):
    """
    Serializer para categorías de ejercicios
    """
    class Meta:
        model = ExerciseCategory
        fields = ['id', 'name', 'description', 'created_at']
        read_only_fields = ['id', 'created_at']


class ExerciseSerializer(serializers.ModelSerializer):
    """
    Serializer para ejercicios
    """
    muscle_groups = MuscleGroupSerializer(many=True, read_only=True)
    muscle_group_ids = serializers.PrimaryKeyRelatedField(
        queryset=MuscleGroup.objects.all(),
        many=True,
        write_only=True,
        required=False,
        source='muscle_groups'
    )
    category_name = serializers.CharField(source='category.name', read_only=True)
    created_by_username = serializers.CharField(
        source='created_by.username', 
        read_only=True,
        allow_null=True
    )
    
    class Meta:
        model = Exercise
        fields = ['id', 'name', 'description', 'category', 'category_name',
                  'muscle_groups', 'muscle_group_ids', 'is_global', 
                  'created_by', 'created_by_username', 'created_at', 'updated_at']
        read_only_fields = ['id', 'is_global', 'created_by', 'created_at', 'updated_at']
    
    def create(self, validated_data):
        # Solo administradores pueden crear ejercicios globales
        user = self.context['request'].user
        validated_data['created_by'] = user
        validated_data['is_global'] = False
        
        muscle_groups = validated_data.pop('muscle_groups', [])
        exercise = Exercise.objects.create(**validated_data)
        exercise.muscle_groups.set(muscle_groups)
        return exercise


class SetLogSerializer(serializers.ModelSerializer):
    """
    Serializer para series individuales
    """
    pace = serializers.SerializerMethodField()
    
    class Meta:
        model = SetLog
        fields = ['id', 'set_number', 'reps', 'weight', 'distance', 
                  'duration_seconds', 'time_seconds', 'pace', 'notes', 'created_at']
        read_only_fields = ['id', 'created_at']
    
    def get_pace(self, obj):
        return obj.calculate_pace()


class ExerciseLogSerializer(serializers.ModelSerializer):
    """
    Serializer para ejercicios dentro de una sesión
    """
    sets = SetLogSerializer(many=True)
    exercise_name = serializers.CharField(source='exercise.name', read_only=True)
    exercise_category = serializers.CharField(
        source='exercise.category.name', 
        read_only=True
    )
    volume = serializers.SerializerMethodField()
    estimated_1rm = serializers.SerializerMethodField()
    
    class Meta:
        model = ExerciseLog
        fields = ['id', 'exercise', 'exercise_name', 'exercise_category', 
                  'order', 'sets', 'volume', 'estimated_1rm', 'notes', 'created_at']
        read_only_fields = ['id', 'created_at']
    
    def get_volume(self, obj):
        return float(obj.calculate_volume())
    
    def get_estimated_1rm(self, obj):
        return float(obj.calculate_estimated_1rm())


class WorkoutSessionSerializer(serializers.ModelSerializer):
    """
    Serializer para sesiones de entrenamiento completas
    """
    exercise_logs = ExerciseLogSerializer(many=True, read_only=True)
    
    class Meta:
        model = WorkoutSession
        fields = ['id', 'date', 'title', 'notes', 'duration_minutes', 
                  'total_volume', 'exercise_logs', 'created_at', 'updated_at']
        read_only_fields = ['id', 'total_volume', 'created_at', 'updated_at']
    
    def create(self, validated_data):
        validated_data['user'] = self.context['request'].user
        return super().create(validated_data)


class WorkoutSessionCreateSerializer(serializers.ModelSerializer):
    """
    Serializer para crear sesiones con ejercicios y series anidadas
    """
    exercise_logs = ExerciseLogSerializer(many=True)
    
    class Meta:
        model = WorkoutSession
        fields = ['date', 'title', 'notes', 'duration_minutes', 'exercise_logs']
    
    @transaction.atomic
    def create(self, validated_data):
        exercise_logs_data = validated_data.pop('exercise_logs')
        validated_data['user'] = self.context['request'].user
        
        workout_session = WorkoutSession.objects.create(**validated_data)
        
        for exercise_log_data in exercise_logs_data:
            sets_data = exercise_log_data.pop('sets')
            exercise_log = ExerciseLog.objects.create(
                workout_session=workout_session,
                **exercise_log_data
            )
            
            for set_data in sets_data:
                SetLog.objects.create(
                    exercise_log=exercise_log,
                    **set_data
                )
        
        # Calcular volumen total
        workout_session.calculate_total_volume()
        workout_session.save()
        
        return workout_session


class WorkoutSessionUpdateSerializer(serializers.ModelSerializer):
    """
    Serializer para actualizar sesiones existentes
    """
    class Meta:
        model = WorkoutSession
        fields = ['date', 'title', 'notes', 'duration_minutes']


class PersonalRecordSerializer(serializers.ModelSerializer):
    """
    Serializer para récords personales
    """
    exercise_name = serializers.CharField(source='exercise.name', read_only=True)
    record_type_display = serializers.CharField(
        source='get_record_type_display', 
        read_only=True
    )
    
    class Meta:
        model = PersonalRecord
        fields = ['id', 'exercise', 'exercise_name', 'record_type', 
                  'record_type_display', 'value', 'achieved_date', 
                  'notes', 'created_at']
        read_only_fields = ['id', 'created_at']


class WorkoutStatsSerializer(serializers.Serializer):
    """
    Serializer para estadísticas de entrenamiento
    """
    total_sessions = serializers.IntegerField()
    total_volume = serializers.DecimalField(max_digits=12, decimal_places=2)
    total_exercises = serializers.IntegerField()
    total_sets = serializers.IntegerField()
    average_volume_per_session = serializers.DecimalField(max_digits=12, decimal_places=2)
    most_trained_exercise = serializers.CharField()
    personal_records_count = serializers.IntegerField()


class ExerciseProgressSerializer(serializers.Serializer):
    """
    Serializer para el progreso de un ejercicio específico
    """
    date = serializers.DateField()
    max_weight = serializers.DecimalField(max_digits=8, decimal_places=2, allow_null=True)
    total_volume = serializers.DecimalField(max_digits=10, decimal_places=2)
    total_sets = serializers.IntegerField()
    total_reps = serializers.IntegerField()
    estimated_1rm = serializers.DecimalField(max_digits=8, decimal_places=2)

