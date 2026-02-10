from django.db import models

class Vehicle(models.Model):
    vehicle_name = models.CharField(max_length=100)
    vehicle_brand = models.CharField(max_length=100)
    vehicle_year = models.IntegerField()

    def __str__(self):
        return self.vehicle_name