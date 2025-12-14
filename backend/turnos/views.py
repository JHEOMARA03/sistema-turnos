from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db import transaction

from .models import Turno, Servicio, TicketHistory
from .serializers import (
    TurnoSerializer,
    ServicioSerializer,
    TicketHistorySerializer
)

from asgiref.sync import async_to_sync
from channels.layers import get_channel_layer

# -----------------------------
#   SERVICIOS
# -----------------------------
class ServicioViewSet(viewsets.ModelViewSet):
    queryset = Servicio.objects.all()
    serializer_class = ServicioSerializer

# -----------------------------
#   TURNOS
# -----------------------------
class TurnoViewSet(viewsets.ModelViewSet):
    queryset = Turno.objects.all().select_related('servicio')
    serializer_class = TurnoSerializer

    # Crear turno automáticamente (A-1, A-2, A-3...)
    def create(self, request, *args, **kwargs):
        servicio_id = request.data.get('servicio_id')
        if not servicio_id:
            return Response({'detail': 'servicio_id requerido'}, status=status.HTTP_400_BAD_REQUEST)

        try:
            servicio = Servicio.objects.get(pk=servicio_id)
        except Servicio.DoesNotExist:
            return Response({'detail': 'servicio no encontrado'}, status=status.HTTP_404_NOT_FOUND)

        # Crear turno con autoincremento por servicio
        with transaction.atomic():
            ultimo = (
                Turno.objects.filter(servicio=servicio)
                .order_by('-numero')
                .select_for_update()
                .first()
            )
            numero = (ultimo.numero + 1) if ultimo else 1
            turno = Turno.objects.create(
                servicio=servicio,
                numero=numero,
                usuario=request.user if request.user.is_authenticated else None
            )

        serializer = self.get_serializer(turno)

        # Notificar a la sala WebSocket
        channel_layer = get_channel_layer()
        async_to_sync(channel_layer.group_send)(
            f"servicio_{servicio.id}",
            {"type": "turno_actualizado", "data": serializer.data}
        )

        return Response(serializer.data, status=status.HTTP_201_CREATED)

    # Cambiar estado del turno + registrar historial
    @action(detail=True, methods=['post'])
    def set_estado(self, request, pk=None):
        turno = self.get_object()
        nuevo_estado = request.data.get("estado")

        if nuevo_estado not in dict(Turno.ESTADOS):
            return Response(
                {"detail": "estado inválido"},
                status=status.HTTP_400_BAD_REQUEST
            )

        estado_anterior = turno.estado
        turno.estado = nuevo_estado
        turno.save()

        # Registrar historial
        TicketHistory.objects.create(
            turno=turno,
            usuario=request.user if request.user.is_authenticated else None,
            estado_anterior=estado_anterior,
            estado_nuevo=nuevo_estado,
            comentario=request.data.get("comentario", "")
        )

        serializer = self.get_serializer(turno)

        # Notificación WebSocket
        channel_layer = get_channel_layer()
        async_to_sync(channel_layer.group_send)(
            f"servicio_{turno.servicio.id}",
            {"type": "turno_actualizado", "data": serializer.data}
        )

        return Response(serializer.data)
# -----------------------------
#   HISTORIAL DE TURNOS
# -----------------------------
class TicketHistoryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = TicketHistory.objects.all().order_by('-fecha_cambio')
    serializer_class = TicketHistorySerializer
