from django.shortcuts import render
from django.shortcuts import redirect
from django.contrib import messages
from .forms import QueryForm
from django.conf import settings

# Create your views here.
def home(request):
    return render(request, 'home.html')

def room(request):
    return render(request, 'rooms.html')

def facility(request):
    return render(request, 'facilities.html')

def gallery(request):
    return render(request, 'gallery.html')

def query_view(request):
    if request.method == 'POST':
        form = QueryForm(request.POST)
        if form.is_valid():
            form.save()

            # ✅ Flash success message
            messages.success(request, "Your query has been submitted successfully! We’ll contact you soon.")

            return render(request, 'thank_you.html')
        else:
            messages.error(request, "Please correct the errors in the form.")
    else:
        form = QueryForm()

    return render(request, 'home.html', {'form': form})
            
            



