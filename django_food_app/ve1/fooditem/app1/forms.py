from django import forms
class FoodItemForm(forms.Form):
    CHOICES = [
        ('Vegetable', 'Vegetable'),
        ('Fruit', 'Fruit'),
        ('Nuts', 'Nuts'),
    ]
    Type = forms.ChoiceField(choices=CHOICES, label="Type:")

    Name = forms.CharField(label = "Name", max_length = 50)
    vitaminpresent = forms.CharField(label="Vitamin", max_length=50)
