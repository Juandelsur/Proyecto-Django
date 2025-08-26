from django.urls import path
from . import views

app_name = 'taller'

urlpatterns = [
    # API Endpoints

    # Estadísticas generales
    path('api/estadisticas/', views.api_estadisticas, name='api_estadisticas'),

    # APIs para mecánicos
    path('api/mecanicos/', views.api_mecanicos_list, name='api_mecanicos_list'),
    path('api/mecanicos/<int:pk>/', views.api_mecanico_detail, name='api_mecanico_detail'),

    # APIs para vehículos
    path('api/vehiculos/', views.api_vehiculos_list, name='api_vehiculos_list'),
    path('api/vehiculos/<int:pk>/', views.api_vehiculo_detail, name='api_vehiculo_detail'),

    # APIs para procedimientos
    path('api/procedimientos/', views.api_procedimientos_list, name='api_procedimientos_list'),
    path('api/procedimientos/<int:pk>/', views.api_procedimiento_detail, name='api_procedimiento_detail'),
]
