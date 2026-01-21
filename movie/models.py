from django.db import models

class Movie(models.Model):
    name = models.CharField(max_length=150)
    rejissor = models.CharField(max_length=150)
    year = models.PositiveIntegerField()
    duration = models.PositiveIntegerField()
    rating = models.DecimalField(max_digits=2, decimal_places=1)
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.name
    