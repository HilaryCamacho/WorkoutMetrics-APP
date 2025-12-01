from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from .views import (
    UserRegistrationView, UserProfileView,
    MuscleGroupViewSet, ExerciseCategoryViewSet, ExerciseViewSet,
    WorkoutSessionViewSet, PersonalRecordViewSet,
    DashboardView, ExerciseProgressView
)

# Router para los ViewSets
router = DefaultRouter()
router.register(r'muscle-groups', MuscleGroupViewSet, basename='musclegroup')
router.register(r'categories', ExerciseCategoryViewSet, basename='category')
router.register(r'exercises', ExerciseViewSet, basename='exercise')
router.register(r'workouts', WorkoutSessionViewSet, basename='workout')
router.register(r'records', PersonalRecordViewSet, basename='record')

urlpatterns = [
    # Autenticación
    path('auth/register/', UserRegistrationView.as_view(), name='register'),
    path('auth/login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('auth/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    
    # Perfil de usuario
    path('profile/', UserProfileView.as_view(), name='user-profile'),
    
    # Dashboard y métricas
    path('dashboard/', DashboardView.as_view(), name='dashboard'),
    path('progress/<int:exercise_id>/', ExerciseProgressView.as_view(), name='exercise-progress'),
    
    # ViewSets
    path('', include(router.urls)),
]

