from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import (
    User, MuscleGroup, ExerciseCategory, Exercise,
    WorkoutSession, ExerciseLog, SetLog, PersonalRecord
)


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ['username', 'email', 'role', 'preferred_unit', 'created_at']
    list_filter = ['role', 'preferred_unit', 'is_staff', 'is_active']
    search_fields = ['username', 'email', 'first_name', 'last_name']
    
    fieldsets = BaseUserAdmin.fieldsets + (
        ('Información Adicional', {
            'fields': ('role', 'preferred_unit')
        }),
    )


@admin.register(MuscleGroup)
class MuscleGroupAdmin(admin.ModelAdmin):
    list_display = ['name', 'created_at']
    search_fields = ['name']


@admin.register(ExerciseCategory)
class ExerciseCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'created_at']
    search_fields = ['name']


@admin.register(Exercise)
class ExerciseAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'is_global', 'created_by', 'created_at']
    list_filter = ['is_global', 'category']
    search_fields = ['name', 'description']
    filter_horizontal = ['muscle_groups']
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related(
            'category', 'created_by'
        ).prefetch_related('muscle_groups')


class SetLogInline(admin.TabularInline):
    model = SetLog
    extra = 1
    fields = ['set_number', 'reps', 'weight', 'distance', 'duration_seconds', 'notes']


class ExerciseLogInline(admin.StackedInline):
    model = ExerciseLog
    extra = 1
    fields = ['exercise', 'order', 'notes']


@admin.register(WorkoutSession)
class WorkoutSessionAdmin(admin.ModelAdmin):
    list_display = ['user', 'date', 'title', 'total_volume', 'created_at']
    list_filter = ['date', 'user']
    search_fields = ['title', 'notes', 'user__username']
    date_hierarchy = 'date'
    inlines = [ExerciseLogInline]
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('user')


@admin.register(ExerciseLog)
class ExerciseLogAdmin(admin.ModelAdmin):
    list_display = ['workout_session', 'exercise', 'order', 'created_at']
    list_filter = ['workout_session__date', 'exercise']
    search_fields = ['exercise__name', 'notes']
    inlines = [SetLogInline]
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related(
            'workout_session', 'exercise'
        )


@admin.register(SetLog)
class SetLogAdmin(admin.ModelAdmin):
    list_display = ['exercise_log', 'set_number', 'reps', 'weight', 
                    'distance', 'duration_seconds', 'created_at']
    list_filter = ['exercise_log__workout_session__date']
    search_fields = ['exercise_log__exercise__name', 'notes']
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related(
            'exercise_log__exercise', 'exercise_log__workout_session'
        )


@admin.register(PersonalRecord)
class PersonalRecordAdmin(admin.ModelAdmin):
    list_display = ['user', 'exercise', 'record_type', 'value', 'achieved_date', 'created_at']
    list_filter = ['record_type', 'achieved_date', 'user']
    search_fields = ['user__username', 'exercise__name']
    date_hierarchy = 'achieved_date'
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('user', 'exercise')

