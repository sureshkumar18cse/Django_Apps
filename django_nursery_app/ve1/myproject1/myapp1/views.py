from django.shortcuts import render, redirect, get_object_or_404
from .models import Plant_Details
from .forms import PlantDetailsForm

# Insert plant details
def insert_plant(request):
    if request.method == "POST":
        form = PlantDetailsForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('show_plants')
    else:
        form = PlantDetailsForm()
    return render(request, 'myapp1/insert.html', {'form': form})

# Update plant details
def update_plant(request, id):
    plant = get_object_or_404(Plant_Details, id=id)
    if request.method == "POST":
        form = PlantDetailsForm(request.POST, instance=plant)
        if form.is_valid():
            form.save()
            return redirect('show_plants')
    else:
        form = PlantDetailsForm(instance=plant)
    return render(request, 'myapp1/update.html', {'form': form, 'plant': plant})

# Show all plant details
def show_plants(request):
    plants = Plant_Details.objects.all()
    return render(request, 'myapp1/show.html', {'plants': plants})

# Delete plant details
def delete_plant(request, id):
    plant = get_object_or_404(Plant_Details, id=id)
    if request.method == "POST":
        # Confirmed deletion
        plant.delete()
        return redirect('/show')
    # GET: show confirmation page
    return render(request, 'myapp1/delete.html', {'plant': plant})

def search_plant(request, id):
    plant = get_object_or_404(Plant_Details, id=id)
    '''if request.method == "POST":
        form = PlantDetailsForm(request.POST, instance=plant)
        if form.is_valid():
            form.save()
            return redirect('show_plants')
    else:
        form = PlantDetailsForm(instance=plant)'''
    return render(request, 'myapp1/search.html', { 'plant': plant})

'''from django.shortcuts import render, redirect, get_object_or_404
from .models import Plant_Details
from .forms import PlantDetailsForm

# Insert plant details
def insert_plant(request):
    if request.method == "POST":
        form = PlantDetailsForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('show_plants')
    else:
        form = PlantDetailsForm()
    return render(request, 'myapp1/insert.html', {'form': form})

# Update plant details
def update_plant(request, id):
    plant = get_object_or_404(Plant_Details, id=id)   
    if request.method == "POST":
        form = PlantDetailsForm(request.POST, instance=plant)
        if form.is_valid():
            form.save()
            return redirect('/show') # use name parameter or  actual link  
    else: 
        form = PlantDetailsForm(instance=plant)
    return render(request, 'myapp1/update.html', {'form': form, 'plant': plant})

# Show all plant details
def show_plants(request):
    plants = Plant_Details.objects.all()
    return render(request, 'myapp1/show.html', {'plants': plants})'''
