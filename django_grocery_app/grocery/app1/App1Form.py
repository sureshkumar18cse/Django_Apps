from django import forms
class GroceryForm(forms.Form):
    CHOICES = [
        ('oil', 'Oil'),
        ('grains', 'Grains'),
        ('cosmetics', 'Cosmetics'),
    ]
    Type = forms.ChoiceField(choices=CHOICES, label="Type:")

    Name = forms.CharField(label = "Name", max_length = 10)
    #Type = forms.CharField(label = "Type", max_length = 10)
    Quantity = forms.CharField(label = "Quantity", max_length = 10)
    RatePerUnit = forms.CharField(label = "Rate Per Unit:", max_length = 10)    