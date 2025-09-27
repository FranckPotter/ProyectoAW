from django.db import models

# Create your models here.

from django.conf import settings
from django.db import models

class Finca(models.Model):
    # Usa AUTH_USER_MODEL en lugar de importar Usuario
    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="fincas"
    )
    nombre = models.CharField(max_length=100)
    area_total = models.DecimalField(max_digits=10, decimal_places=2)



    ubicacion = models.TextField(blank=True, null=True)
    fecha_creacion = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.nombre

class Parcela(models.Model):


    finca = models.ForeignKey("fincas.Finca", on_delete=models.CASCADE, related_name="parcelas")
    nombre = models.CharField(max_length=100)
    area = models.DecimalField(max_digits=10, decimal_places=2)
    geometria = models.TextField(blank=True, null=True)  # Placeholder
    tipo_suelo = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.nombre} - {self.finca.nombre}"
