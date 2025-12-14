from django.db.models.signals import pre_save
from django.dispatch import receiver
from .models import Turno, TicketHistory

@receiver(pre_save, sender=Turno)
def crear_historial_turno(sender, instance, **kwargs):
    if instance.pk:
        # Solo si el Turno ya existe (update)
        turno_anterior = Turno.objects.get(pk=instance.pk)
        if turno_anterior.estado != instance.estado:
            TicketHistory.objects.create(
                turno=instance,
                usuario=instance.usuario,
                estado_anterior=turno_anterior.estado,
                estado_nuevo=instance.estado
            )