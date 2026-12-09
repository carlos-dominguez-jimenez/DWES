from django.urls import path
from . import views

# ==============================================================================
# [NO HACE FALTA CAMBIAR NADA AQUÍ EN EL EXAMEN]
# Los nombres ('item_lista', 'item_create', etc.) son genéricos para que
# no tengas que modificar las etiquetas {% url %} en las plantillas.
# ==============================================================================
urlpatterns = [
    path('', views.index, name='index'),

    # CRUD Modelo 1 (Usuario)
    path('usuarios/', views.usuario_lista, name='usuario_lista'),
    path('usuarios/crear/', views.usuario_form, name='usuario_create'),
    path('usuarios/editar/<int:pk>/', views.usuario_form, name='usuario_editar'),
    path('usuarios/eliminar/<int:pk>/', views.usuario_eliminar, name='usuario_eliminar'),

    # CRUD Modelo 2 (Producto / Genérico)
    path('items/', views.item_lista, name='item_lista'),
    path('items/crear/', views.item_form, name='item_create'),
    path('items/editar/<int:pk>/', views.item_form, name='item_editar'),
    path('items/eliminar/<int:pk>/', views.item_eliminar, name='item_eliminar'),

    # Búsqueda Avanzada y Apartado de Eliminación
    path('buscar/', views.busqueda_avanzada, name='busqueda_avanzada'),
    path('eliminar/', views.panel_eliminacion, name='panel_eliminacion'),
]
