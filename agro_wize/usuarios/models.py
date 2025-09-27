from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.

class Rol(models.Model):
    nombre = models.CharField(max_length=50, unique=True)
    descripcion = models.TextField(blank=True)

    def __str__(self):
        return self.nombre

class Usuario(AbstractUser):
    telefono = models.CharField(max_length=20, blank=True, null=True)
    rol = models.ForeignKey(Rol, on_delete=models.SET_NULL, null=True, blank=True, related_name="usuarios")
    activo = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.username} ({self.rol or 'sin rol'})"