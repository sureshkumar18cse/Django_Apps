# models.py
from django.db import models

class Student(models.Model):
    register_no = models.CharField(max_length=10, unique=True)
    #name = models.CharField(max_length=100)
    name = models.CharField()
    m1 = models.FloatField()
    m2 = models.FloatField()
    m3 = models.FloatField()
    #total = models.FloatField(null=True, blank=True)
    total = models.FloatField(null=True, blank=True)
    average = models.FloatField(null=True, blank=True)
    result = models.CharField(max_length=10, null=True, blank=True)

    ''' def save(self, *args, **kwargs):
        # Derived fields before saving
        self.total = self.m1 + self.m2 + self.m3
        self.average = self.total / 3
        self.result = "PASS" if (self.m1 >= 50 and self.m2 >= 50 and self.m3 >= 50) else "FAIL"
        super().save(*args, **kwargs)'''

    def __str__(self):
        return f"{self.register_no} - {self.name}"
