from django import forms
from .models import Plant_Details

class PlantDetailsForm(forms.ModelForm):
    class Meta:
        model = Plant_Details
        fields = ['plant_name', 'plant_type', 'plant_price', 'plant_benefit']
