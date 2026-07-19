from django.db import models

class Plant_Details(models.Model):
    PLANT_TYPES = [
        ('Flowering', 'Flowering'),
        ('Non-Flowering', 'Non-Flowering'),
        ('Herb', 'Herb'),
        ('Shrub', 'Shrub'),
        ('Tree', 'Tree'),
    ]
    
    plant_name = models.CharField(max_length=100)
    plant_type = models.CharField(max_length=50, choices=PLANT_TYPES)
    plant_price = models.FloatField()
    plant_benefit = models.TextField()

    def __str__(self):
        return self.plant_name
