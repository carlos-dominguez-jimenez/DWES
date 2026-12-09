from django.db import models
from django.utils import timezone


# ==============================================================================
# [CAMBIAR EN EL EXAMEN - PASO 1]: MODELO 1 (USUARIO)
# Si te piden cambiar campos de Usuario (ej: añadir email, telefono, etc.),
# modifícalos aquí.
# ==============================================================================
class Usuario(models.Model):
    id = models.IntegerField(primary_key=True, unique=True)
    nombre = models.CharField(max_length=100)
    apellidos = models.CharField(max_length=150)
    fecha_alta = models.DateField(default=timezone.now)

    def __str__(self):
        # Este texto es el que aparecerá en los desplegables y en el panel de eliminación
        return f"{self.id} - {self.nombre} {self.apellidos}"


# ==============================================================================
# [CAMBIAR EN EL EXAMEN - PASO 2]: MODELO 2 (ACTUALMENTE: Producto)
# 1. Cambia el nombre de la clase 'Producto' por el que pida el examen (ej: Coche, Libro...).
# 2. Cambia las opciones del desplegable (OPCIONES).
# 3. Cambia los atributos según el enunciado (manteniendo la ForeignKey a Usuario si te piden relación).
# ==============================================================================
class Producto(models.Model):
    OPCIONES = [
        ("OP1", "Electrónica"),
        ("OP2", "Hogar"),
        ("OP3", "Ropa y Calzado"),
        ("OP4", "Alimentación"),
    ]

    nombre = models.CharField(max_length=200)
    descripcion = models.TextField()
    categoria = models.CharField(max_length=3, choices=OPCIONES, default="OP1")
    precio = models.DecimalField(max_digits=8, decimal_places=2)
    fecha_registro = models.DateField(default=timezone.now)
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE, related_name="productos")

    def __str__(self):
        # Resumen que se mostrará automáticamente en listas y eliminación
        return f"{self.nombre} ({self.precio} €)"
