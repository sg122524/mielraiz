from django.db import models
from django.contrib.auth.models import AbstractUser

class Usuario(AbstractUser):

    es_cliente = models.BooleanField(default=True)

    es_productor = models.BooleanField(default=False)

    es_repartidor = models.BooleanField(default=False)

    telefono = models.CharField(max_length=20, blank=True)

    foto_perfil = models.ImageField(
        upload_to='perfiles/',
        blank=True,
        null=True
    )

    def __str__(self):
        return self.username