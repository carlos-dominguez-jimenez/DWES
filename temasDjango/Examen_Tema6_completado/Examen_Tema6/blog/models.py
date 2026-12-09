# blog/models.py
from django.db import models
from django.utils import timezone


class Usuario(models.Model):
    id = models.IntegerField(primary_key=True, unique=True)
    nombre = models.CharField(max_length=100)
    apellidos = models.CharField(max_length=150)
    fecha_alta = models.DateField(default=timezone.now)

    def __str__(self):
        return f"{self.id} - {self.nombre} {self.apellidos}"


class Producto(models.Model):
    CATEGORIAS = [
        ("ELE", "Electrónica"),
        ("ROP", "Ropa y Calzado"),
        ("HOG", "Hogar"),
        ("ALI", "Alimentación"),
    ]

    nombre = models.CharField(max_length=200)
    descripcion = models.TextField()
    categoria = models.CharField(max_length=3, choices=CATEGORIAS, default="ELE")
    precio = models.DecimalField(max_digits=8, decimal_places=2)
    fecha_registro = models.DateField(default=timezone.now)
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE, related_name="productos")

    def __str__(self):
        return self.nombre