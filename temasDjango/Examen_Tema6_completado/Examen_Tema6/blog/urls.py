# blog/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),

    # CRUD Usuarios
    path('usuarios/', views.usuario_lista, name='usuario_lista'),
    path('usuarios/crear/', views.usuario_create, name='usuario_create'),
    path('usuarios/editar/<int:usuario_id>/', views.usuario_editar, name='usuario_editar'),
    path('usuarios/eliminar/<int:usuario_id>/', views.usuario_eliminar, name='usuario_eliminar'),

    # CRUD Productos (antes Artículos)
    path('productos/', views.producto_lista, name='producto_lista'),
    path('productos/crear/', views.producto_create, name='producto_create'),
    path('productos/editar/<int:producto_id>/', views.producto_editar, name='producto_editar'),
    path('productos/eliminar/<int:producto_id>/', views.producto_eliminar, name='producto_eliminar'),

    # Búsqueda Avanzada y Apartado de Eliminación
    path('productos/buscar-avanzado/', views.producto_buscar_avanzado, name='producto_buscar_avanzado'),
    path('panel-eliminacion/', views.panel_eliminacion, name='panel_eliminacion'),
]