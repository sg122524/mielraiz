from django.db import models
from django.conf import settings

class Productor(models.Model):

    usuario = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    nombre_finca = models.CharField(max_length=100)

    ubicacion = models.CharField(max_length=200)

    historia = models.TextField()

    foto = models.ImageField(
        upload_to='fincas/',
        blank=True,
        null=True
    )

    foto_productor = models.ImageField(
        upload_to='productores/',
        blank=True,
        null=True
    )

    video_finca = models.URLField(
        blank=True,
        null=True
    )

    frase = models.CharField(
        max_length=200,
        blank=True,
        null=True
    )

    certificado = models.FileField(
        upload_to='certificados/',
        blank=True,
        null=True
    )

    latitud = models.FloatField()

    longitud = models.FloatField()

    def __str__(self):
        return self.nombre_finca