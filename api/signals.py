from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import WorkoutSession


@receiver(post_save, sender=WorkoutSession)
def update_workout_volume(sender, instance, created, **kwargs):
    """
    Actualiza el volumen total cuando se guarda una sesión
    """
    if not created:
        # Recalcular volumen después de actualizar
        instance.calculate_total_volume()
        if instance.total_volume != instance._state.db_instance.total_volume:
            WorkoutSession.objects.filter(pk=instance.pk).update(
                total_volume=instance.total_volume
            )

