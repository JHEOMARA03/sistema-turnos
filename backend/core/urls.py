from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from turnos.views import TurnoViewSet, ServicioViewSet, TicketHistoryViewSet
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)
from django.http import HttpResponse

# Router API
router = DefaultRouter()
router.register(r'servicios', ServicioViewSet)
router.register(r'turnos', TurnoViewSet)
router.register(r'historial', TicketHistoryViewSet)

def raiz(request):
    return HttpResponse("API de Gestión de Turnos funcionando")

urlpatterns = [
    path('admin/', admin.site.urls),

    # API principal
    path('api/', include(router.urls)),

    # JWT AUTH
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    # raíz
    path('', raiz),
]

