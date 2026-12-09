from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),

    # CRUD Usuarios
    path('usuarios/', views.usuario_lista, name='usuario_lista'),
    path('usuarios/crear/', views.usuario_create, name='usuario_create'),
    path('usuarios/editar/<int:usuario_id>/', views.usuario_editar, name='usuario_editar'),
    path('usuarios/eliminar/<int:usuario_id>/', views.usuario_eliminar, name='usuario_eliminar'),

    # CRUD Artículos
    path('articulos/', views.articulo_lista, name='articulo_lista'),
    path('articulos/crear/', views.articulo_create, name='articulo_create'),
    path('articulos/editar/<int:articulo_id>/', views.articulo_editar, name='articulo_editar'),
    path('articulos/eliminar/<int:articulo_id>/', views.articulo_eliminar, name='articulo_eliminar'),

    # Búsqueda Avanzada y Apartado de Eliminación
    path('articulos/buscar-avanzado/', views.articulo_buscar_avanzado, name='articulo_buscar_avanzado'),
    path('panel-eliminacion/', views.panel_eliminacion, name='panel_eliminacion'),
]
