from django.shortcuts import render
# Create your views here.
from .App1Form import GroceryForm
from .models import Grocery

def grocery_entry(request):
    grocery = GroceryForm()
    return render(request, "app1/grocery_entry.html", context={"grocery":grocery})
    
def addGroceryDetails(request):
    if request.method == "POST":
        form = GroceryForm(request.POST)
        if form.is_valid():
            # Extract cleaned data from the form
            name = form.cleaned_data['Name']
            type1 = form.cleaned_data['Type']
            quantity = form.cleaned_data['Quantity']
            rate = form.cleaned_data['RatePerUnit']
            amount = float(quantity)*float(rate)
            Grocery.objects.create(Name = name, Type = type1, Quantity = quantity, RatePerUnit = rate, Amount = amount)
            
            return render(request, "app1/success.html", {"name":name})
        else:
            form = GroceryForm()
            return render(request, "app1/grocery_entry.html", {"grocery":form})
            
            
                
            


