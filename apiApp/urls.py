from django.urls import path
from . import views

app_name = 'trabajadores'

urlpatterns = [
    path('', views.index, name='agregar'),
    path('empleados/', views.listar_empleados, name='empleados'),
    path('actualizarEmpleado/<int:id>/', views.editar_empleado, name='editar'),
    path('eliminarEmpleado/<int:id>/', views.eliminar_empleado, name='eliminar'),

    # API URLs
    path('api/trabajadores/', views.lista_empleados, name='api_lista_empleados'),
    path('api/trabajadores/<int:id>/', views.detalle_empleado, name='api_detalle_empleado'),
]