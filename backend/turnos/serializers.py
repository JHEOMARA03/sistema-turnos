from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import Turno, Servicio, TicketHistory

User = get_user_model()

class ServicioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Servicio
        fields = ['id', 'nombre']


class TurnoSerializer(serializers.ModelSerializer):
    servicio = ServicioSerializer(read_only=True)
    servicio_id = serializers.PrimaryKeyRelatedField(
        queryset=Servicio.objects.all(), source='servicio', write_only=True
    )
    usuario_nombre = serializers.ReadOnlyField(source='usuario.username')

    class Meta:
        model = Turno
        fields = [
            'id', 'servicio', 'servicio_id', 'numero',
            'usuario', 'usuario_nombre', 'estado', 'creado', 'actualizado'
        ]
        read_only_fields = ['id', 'numero', 'creado', 'actualizado', 'servicio', 'usuario_nombre']

    def validate(self, attrs):
        # Si se usa servicio_id, DRF ya validó la FK. Aquí podemos añadir reglas de negocio.
        # Por ejemplo: impedir crear turno si servicio está inactivo (si tu modelo tuviera is_active).
        servicio = attrs.get('servicio')  # viene por source='servicio'
        if servicio is None:
            raise serializers.ValidationError({'servicio_id': 'servicio_id es requerido.'})
        # ejemplo condicional (descomenta si tu modelo Servicio tiene is_active)
        # if not servicio.is_active:
        #     raise serializers.ValidationError({'servicio_id': 'El servicio no está activo.'})
        return attrs

    def create(self, validated_data):
        # Dejamos la lógica de numeración en la view (transaction), pero si quieres centralizarla aquí,
        # puedes implementar el auto-incremento por servicio.
        return super().create(validated_data)


class TicketHistorySerializer(serializers.ModelSerializer):
    turno_numero = serializers.ReadOnlyField(source='turno.numero')
    servicio_nombre = serializers.ReadOnlyField(source='turno.servicio.nombre')
    usuario_nombre = serializers.ReadOnlyField(source='usuario.username')

    class Meta:
        model = TicketHistory
        fields = [
            'id',
            'turno_numero',
            'servicio_nombre',
            'usuario_nombre',
            'estado_anterior',
            'estado_nuevo',
            'fecha_cambio',
            'comentario',
        ]
        read_only_fields = ['id', 'turno_numero', 'servicio_nombre', 'usuario_nombre', 'fecha_cambio']
