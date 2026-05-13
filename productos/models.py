from django.db import models
from productores.models import Productor

class Producto(models.Model):

    nombre = models.CharField(max_length=100)

    descripcion = models.TextField()

    precio = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    stock = models.PositiveIntegerField()

    imagen = models.ImageField(
        upload_to='productos/'
    )

    productor = models.ForeignKey(
        Productor,
        on_delete=models.CASCADE
    )

    certificado = models.FileField(
        upload_to='certificados_productos/',
        blank=True,
        null=True
    )

    disponible = models.BooleanField(default=True)

    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nombre