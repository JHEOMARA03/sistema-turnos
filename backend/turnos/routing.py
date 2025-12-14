# turnos/routing.py
from django.urls import re_path
from . import consumers

websocket_urlpatterns = [
    re_path(r'ws/turnos/(?P<servicio_id>\d+)/$', consumers.TurnoConsumer.as_asgi()),
]
