from django.db import models


class Food(models.Model):
    tittle = models.CharField(max_length=30)
    created_region = models.CharField(max_length=30)
    price = models.IntegerField()
    tarkibi = models.CharField(max_length=100)
    desc = models.CharField(max_length=100)

    def __str__(self):
        return self.tittle
