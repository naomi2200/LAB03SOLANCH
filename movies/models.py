from django.db import models


class Movie(models.Model):
    titulo = models.CharField(max_length=100)
    director = models.CharField(max_length=100)
    genero = models.CharField(max_length=50)
    estreno = models.IntegerField()
    rating = models.DecimalField(max_digits=3, decimal_places=1)
    imagen = models.ImageField(upload_to='peliculas/', blank=True, null=True)

    def __str__(self):
        return f"{self.titulo} ({self.estreno})"