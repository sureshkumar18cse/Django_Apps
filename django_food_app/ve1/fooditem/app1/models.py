from django.db import models

# Create your models here.
class FoodItem(models.Model):
    Name = models.CharField(max_length=100)
    Type = models.CharField(max_length=50)
    vitaminpresent = models.CharField(max_length=50)
    
    def __str__(self):
        return f"{self.Name} {self.Type} -vitamin: {self.vitaminpresent}"