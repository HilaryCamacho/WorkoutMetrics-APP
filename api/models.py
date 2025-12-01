from django.contrib.auth.models import AbstractUser
from django.db import models
from django.core.validators import MinValueValidator
from decimal import Decimal
import math


class User(AbstractUser):
    """
    Usuario personalizado con roles y preferencias
    """
    ROLE_CHOICES = [
        ('athlete', 'Atleta'),
        ('admin', 'Administrador'),
    ]
    
    UNIT_CHOICES = [
        ('kg', 'Kilogramos'),
        ('lbs', 'Libras'),
    ]
    
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='athlete')
    preferred_unit = models.CharField(max_length=3, choices=UNIT_CHOICES, default='kg')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'users'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.username} ({self.get_role_display()})"


class MuscleGroup(models.Model):
    """
    Grupos musculares (Pecho, Espalda, Piernas, etc.)
    """
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'muscle_groups'
        ordering = ['name']
    
    def __str__(self):
        return self.name


class ExerciseCategory(models.Model):
    """
    Categorías de ejercicios (Fuerza, Cardio, Flexibilidad, etc.)
    """
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'exercise_categories'
        ordering = ['name']
        verbose_name_plural = 'Exercise Categories'
    
    def __str__(self):
        return self.name


class Exercise(models.Model):
    """
    Ejercicios: predefinidos (globales) o personalizados por usuario
    """
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    category = models.ForeignKey(
        ExerciseCategory, 
        on_delete=models.SET_NULL, 
        null=True,
        related_name='exercises'
    )
    muscle_groups = models.ManyToManyField(
        MuscleGroup, 
        related_name='exercises',
        blank=True
    )
    is_global = models.BooleanField(
        default=False,
        help_text="Ejercicio predefinido disponible para todos los usuarios"
    )
    created_by = models.ForeignKey(
        User, 
        on_delete=models.CASCADE, 
        null=True, 
        blank=True,
        related_name='custom_exercises',
        help_text="Usuario que creó este ejercicio personalizado"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'exercises'
        ordering = ['name']
        indexes = [
            models.Index(fields=['is_global']),
            models.Index(fields=['created_by']),
        ]
    
    def __str__(self):
        prefix = "Global" if self.is_global else f"Custom ({self.created_by})"
        return f"{self.name} - {prefix}"


class WorkoutSession(models.Model):
    """
    Sesión de entrenamiento
    """
    user = models.ForeignKey(
        User, 
        on_delete=models.CASCADE, 
        related_name='workout_sessions'
    )
    date = models.DateField()
    title = models.CharField(max_length=200, blank=True)
    notes = models.TextField(blank=True)
    duration_minutes = models.PositiveIntegerField(
        null=True, 
        blank=True,
        help_text="Duración total del entrenamiento en minutos"
    )
    total_volume = models.DecimalField(
        max_digits=10, 
        decimal_places=2, 
        default=0,
        help_text="Volumen total calculado (series * reps * peso)"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'workout_sessions'
        ordering = ['-date', '-created_at']
        indexes = [
            models.Index(fields=['user', '-date']),
        ]
    
    def __str__(self):
        return f"{self.user.username} - {self.date} - {self.title or 'Entrenamiento'}"
    
    def calculate_total_volume(self):
        """
        Calcula el volumen total de la sesión
        """
        total = Decimal('0')
        for exercise_log in self.exercise_logs.all():
            total += exercise_log.calculate_volume()
        self.total_volume = total
        return total


class ExerciseLog(models.Model):
    """
    Registro de un ejercicio dentro de una sesión
    """
    workout_session = models.ForeignKey(
        WorkoutSession, 
        on_delete=models.CASCADE, 
        related_name='exercise_logs'
    )
    exercise = models.ForeignKey(
        Exercise, 
        on_delete=models.CASCADE,
        related_name='logs'
    )
    order = models.PositiveIntegerField(
        default=0,
        help_text="Orden en que se realizó el ejercicio"
    )
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'exercise_logs'
        ordering = ['workout_session', 'order']
        indexes = [
            models.Index(fields=['workout_session', 'order']),
        ]
    
    def __str__(self):
        return f"{self.exercise.name} en {self.workout_session.date}"
    
    def calculate_volume(self):
        """
        Calcula el volumen total para este ejercicio
        """
        total = Decimal('0')
        for set_log in self.sets.all():
            if set_log.weight and set_log.reps:
                total += Decimal(str(set_log.weight)) * Decimal(str(set_log.reps))
        return total
    
    def calculate_estimated_1rm(self):
        """
        Calcula el 1RM estimado usando la fórmula de Epley
        1RM = peso * (1 + reps/30)
        """
        max_1rm = Decimal('0')
        
        for set_log in self.sets.all():
            if set_log.weight and set_log.reps and set_log.reps > 0:
                weight = Decimal(str(set_log.weight))
                reps = set_log.reps
                
                # Fórmula de Epley
                estimated_1rm = weight * (Decimal('1') + Decimal(str(reps)) / Decimal('30'))
                
                if estimated_1rm > max_1rm:
                    max_1rm = estimated_1rm
        
        return round(max_1rm, 2)


class SetLog(models.Model):
    """
    Registro de una serie dentro de un ejercicio
    """
    exercise_log = models.ForeignKey(
        ExerciseLog, 
        on_delete=models.CASCADE, 
        related_name='sets'
    )
    set_number = models.PositiveIntegerField()
    
    # Para ejercicios de fuerza
    reps = models.PositiveIntegerField(
        null=True, 
        blank=True,
        validators=[MinValueValidator(1)]
    )
    weight = models.DecimalField(
        max_digits=6, 
        decimal_places=2, 
        null=True, 
        blank=True,
        validators=[MinValueValidator(Decimal('0.01'))]
    )
    
    # Para ejercicios de cardio
    distance = models.DecimalField(
        max_digits=8, 
        decimal_places=2, 
        null=True, 
        blank=True,
        help_text="Distancia en kilómetros o millas",
        validators=[MinValueValidator(Decimal('0.01'))]
    )
    duration_seconds = models.PositiveIntegerField(
        null=True, 
        blank=True,
        help_text="Duración en segundos"
    )
    
    # Para tiempo (ej: plancha)
    time_seconds = models.PositiveIntegerField(
        null=True, 
        blank=True,
        help_text="Tiempo de la serie en segundos"
    )
    
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'set_logs'
        ordering = ['exercise_log', 'set_number']
        indexes = [
            models.Index(fields=['exercise_log', 'set_number']),
        ]
    
    def __str__(self):
        return f"Serie {self.set_number} - {self.exercise_log.exercise.name}"
    
    def calculate_pace(self):
        """
        Calcula el ritmo (pace) para ejercicios de cardio: minutos por kilómetro
        """
        if self.distance and self.duration_seconds and self.distance > 0:
            minutes_per_km = (self.duration_seconds / 60) / float(self.distance)
            return round(minutes_per_km, 2)
        return None


class PersonalRecord(models.Model):
    """
    Récords personales automáticamente detectados
    """
    RECORD_TYPE_CHOICES = [
        ('max_weight', 'Peso Máximo'),
        ('max_reps', 'Repeticiones Máximas'),
        ('max_volume', 'Volumen Máximo'),
        ('best_time', 'Mejor Tiempo'),
        ('max_distance', 'Distancia Máxima'),
        ('estimated_1rm', '1RM Estimado'),
    ]
    
    user = models.ForeignKey(
        User, 
        on_delete=models.CASCADE, 
        related_name='personal_records'
    )
    exercise = models.ForeignKey(
        Exercise, 
        on_delete=models.CASCADE,
        related_name='personal_records'
    )
    record_type = models.CharField(max_length=20, choices=RECORD_TYPE_CHOICES)
    value = models.DecimalField(max_digits=10, decimal_places=2)
    set_log = models.ForeignKey(
        SetLog, 
        on_delete=models.CASCADE,
        related_name='personal_records',
        null=True,
        blank=True
    )
    exercise_log = models.ForeignKey(
        ExerciseLog, 
        on_delete=models.CASCADE,
        related_name='personal_records',
        null=True,
        blank=True
    )
    achieved_date = models.DateField()
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'personal_records'
        ordering = ['-achieved_date']
        indexes = [
            models.Index(fields=['user', 'exercise', 'record_type']),
            models.Index(fields=['-achieved_date']),
        ]
        unique_together = [['user', 'exercise', 'record_type']]
    
    def __str__(self):
        return f"{self.user.username} - {self.exercise.name} - {self.get_record_type_display()}: {self.value}"

