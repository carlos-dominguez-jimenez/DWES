from django.db import models
from django.utils import timezone


class Usuario(models.Model):
    id = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=100)
    apellidos = models.CharField(max_length=150)
    fecha_alta = models.DateField(default=timezone.now)

    def __str__(self):
        return f"{self.nombre} {self.apellidos}"


class Articulo(models.Model):
    CATEGORIAS = [
        ("TEC", "Tecnología"),
        ("CIE", "Ciencia"),
        ("CUL", "Cultura"),
        ("DEP", "Deportes"),
    ]

    titulo = models.CharField(max_length=200)
    contenido = models.TextField()
    categoria = models.CharField(max_length=3, choices=CATEGORIAS, default="TEC")
    fecha_publicacion = models.DateField(default=timezone.now)
    autor = models.ForeignKey(Usuario, on_delete=models.CASCADE, related_name="articulos")

    def __str__(self):
        return self.titulo
