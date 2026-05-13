from django.db import models

class Finca(models.Model):

    nombre = models.CharField(max_length=100)

    descripcion = models.TextField()

    historia = models.TextField()

    ubicacion = models.CharField(max_length=200)

    latitud = models.FloatField()
    longitud = models.FloatField()

    imagen = models.ImageField(upload_to='fincas/')
    apicultor = models.ImageField(upload_to='apicultores/')

    def __str__(self):
        return self.nombre