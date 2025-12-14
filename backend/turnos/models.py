from django.db import models
from django.contrib.auth import get_user_model

class Servicio(models.Model):
    nombre = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre

class Turno(models.Model):
    ESTADOS = (
        ('esperando', 'Esperando'),
        ('en_atencion', 'En atención'),
        ('atendido', 'Atendido'),
        ('cancelado', 'Cancelado'),
        ('expirado', 'Expirado'),
    )

    servicio = models.ForeignKey(Servicio, on_delete=models.CASCADE, related_name='turnos')
    numero = models.PositiveIntegerField()
    usuario = models.ForeignKey(get_user_model(), on_delete=models.SET_NULL, null=True, blank=True)
    estado = models.CharField(max_length=20, choices=ESTADOS, default='esperando')
    creado = models.DateTimeField(auto_now_add=True)
    actualizado = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-creado']
        unique_together = ('servicio', 'numero')

    def __str__(self):
        return f"{self.servicio.nombre} - {self.numero} ({self.estado})"
    
class TicketHistory(models.Model):
    turno = models.ForeignKey(Turno, on_delete=models.CASCADE, related_name="historial")
    usuario = models.ForeignKey(get_user_model(), on_delete=models.SET_NULL, null=True, blank=True)
    estado_anterior = models.CharField(max_length=20)
    estado_nuevo = models.CharField(max_length=20)
    fecha_cambio = models.DateTimeField(auto_now_add=True)
    comentario = models.TextField(blank=True)

    def __str__(self):
        return f"Turno {self.turno.numero} cambió de {self.estado_anterior} a {self.estado_nuevo}"