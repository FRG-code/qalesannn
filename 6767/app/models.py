from django.db import models


class Product(models.Model):
    image = models.ImageField()
    title = models.CharField()
    price = models.DecimalField(max_digits=8, decimal_places=2)
    description = models.TextField()

    def __str__(self):
        return self.title