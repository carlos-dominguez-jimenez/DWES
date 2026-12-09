from django.contrib import admin
# [CAMBIAR EN EL EXAMEN]: Si cambias el nombre de 'Producto' en models.py, cámbialo aquí también
from .models import Usuario, Producto

admin.site.register(Usuario)
admin.site.register(Producto)
