#from django.shortcuts import render
''' 2. Define a model called FoodItem having the following fields: Name, Type (ChoiceField-Vegetable, Fruit, Nuts), and VitaminPresent. 
Design a customized admin interface by inheriting from ModelAdmin to display the records in Ascending / Descending order
 of VitaminPresent field and within that alphabetical order of Name field, to filter records based on Type field, Search on Name field.
   Insert 10 records with all possible combinations.'''
from django.shortcuts import render
# Create your views here.
from .forms import FoodItemForm     # Import the form for FoodItem
from .models import FoodItem        # Import the FoodItem model


# Function to display the entry form
def food_entry(request):
    form = FoodItemForm()
    return render(request, "app1/food_entry.html", context={"food": form})


# Function to handle the submitted form data and save it
def addFoodDetails(request):
    if request.method == "POST":
        form = FoodItemForm(request.POST)
        if form.is_valid():
            # Extract cleaned data from the form
            name = form.cleaned_data['Name']
            type1 = form.cleaned_data['Type']
            vitamin = form.cleaned_data['vitaminpresent']

            # Save the record into the database
            FoodItem.objects.create(Name=name, Type=type1, vitaminpresent=vitamin)
                      # After saving, show a success message
            return render(request, "app1/success.html", {"name": name})
        else:
            # If form invalid, redisplay the entry form
            form = FoodItemForm()
            return render(request, "app1/food_entry.html", {"food": form})


# Function to display all FoodItems (like a list page)
def food_list(request):
    # Fetch all records from the FoodItem table
    foods = FoodItem.objects.all().order_by('vitaminpresent', 'Name')
    return render(request, 'app1/food_list.html', {'foods': foods})

         