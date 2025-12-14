from django.contrib import admin
from django.utils.html import format_html
from .models import Servicio, Turno

# --- Servicio ---
@admin.register(Servicio)
class ServicioAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'total_turnos', 'turnos_pendientes', 'turnos_atendidos')
    search_fields = ('nombre',)
    ordering = ('nombre',)

    def total_turnos(self, obj):
        return obj.turnos.count()
    total_turnos.short_description = 'Total Turnos'

    def turnos_pendientes(self, obj):
        return obj.turnos.filter(estado='esperando').count()
    turnos_pendientes.short_description = 'Pendientes'

    def turnos_atendidos(self, obj):
        return obj.turnos.filter(estado='atendido').count()
    turnos_atendidos.short_description = 'Atendidos'


# --- Turno ---
@admin.register(Turno)
class TurnoAdmin(admin.ModelAdmin):
    list_display = ('id', 'servicio', 'numero', 'usuario', 'estado_coloreado', 'creado', 'actualizado')
    list_filter = ('servicio', 'estado', 'creado')
    search_fields = ('numero', 'usuario__username', 'servicio__nombre')
    readonly_fields = ('numero', 'creado', 'actualizado')
    ordering = ('-creado',)

    actions = ['marcar_en_atencion', 'marcar_atendido', 'marcar_cancelado']

    # Colorear el estado para identificar visualmente
    def estado_coloreado(self, obj):
        color_map = {
            'esperando': 'orange',
            'en_atencion': 'blue',
            'atendido': 'green',
            'cancelado': 'red',
            'expirado': 'gray',
        }
        color = color_map.get(obj.estado, 'black')
        return format_html('<b><span style="color: {}">{}</span></b>', color, obj.get_estado_display())
    estado_coloreado.short_description = 'Estado'

    def marcar_en_atencion(self, request, queryset):
        updated = queryset.update(estado='en_atencion')
        self.message_user(request, f"{updated} turno(s) marcados como 'En atención'.")
    marcar_en_atencion.short_description = "Marcar como En atención"

    def marcar_atendido(self, request, queryset):
        updated = queryset.update(estado='atendido')
        self.message_user(request, f"{updated} turno(s) marcados como 'Atendido'.")
    marcar_atendido.short_description = "Marcar como Atendido"

    def marcar_cancelado(self, request, queryset):
        updated = queryset.update(estado='cancelado')
        self.message_user(request, f"{updated} turno(s) marcados como 'Cancelado'.")
    marcar_cancelado.short_description = "Marcar como Cancelado"
