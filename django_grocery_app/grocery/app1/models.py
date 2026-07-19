from django.db import models

# Create your models here.
class Grocery(models.Model):
    Name = models.CharField(max_length=100)
    Type = models.CharField(max_length=10)
    Quantity = models.IntegerField()
    RatePerUnit = models.FloatField()
    Amount = models.FloatField()
    
    def __str__(self):
        return f"{self.Name} {self.Type} {self.Quantity} {self.RatePerUnit} {self.Amount}"