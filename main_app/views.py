from django.shortcuts import render
from django.shortcuts import render

def home(request):
    return render(request, 'home.html')



# 🌐 Basic Pages
def about(request):
    return render(request, 'springs/about.html')

def services(request):
    return render(request, 'springs/services.html')
from django.shortcuts import render, redirect
from .forms import ContactForm

def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, 'springs/sucess.html')
    else:
        form = ContactForm()
    return render(request, 'springs/contact.html', {'form': form})



def feedback(request):
    return render(request, 'springs/feedback.html')

# 🧩 Product Pages
def clutch_springs_damper(request):
    return render(request, 'springs/products/clutch_springs_damper.html')

def clutch_rings(request):
    return render(request, 'springs/products/clutch_rings.html')

def clutch_springs_two(request):
    return render(request, 'springs/products/clutch_springs_two.html')

def tie_rod_end_springs(request):
    return render(request, 'springs/products/tie_rod_end_springs.html')

def gasket_springs(request):
    return render(request, 'springs/products/gasket_springs.html')

def tiller_springs(request):
    return render(request, 'springs/products/tiller_springs.html')

def rotavator_springs(request):
    return render(request, 'springs/products/rotavator_springs.html')

def hose_pipe_rings(request):
    return render(request, 'springs/products/hose_pipe_rings.html')

def starter_springs(request):
    return render(request, 'springs/products/starter_springs.html')

def shocker_springs(request):
    return render(request, 'springs/products/shocker_springs.html')

def cable_outers(request):
    return render(request, 'springs/products/cable_outers.html')

def wire_formings(request):
    return render(request, 'springs/products/wire_formings.html')

def piston_rings(request):
    return render(request, 'springs/products/piston_rings.html')

def auto_mirror_springs(request):
    return render(request, 'springs/products/auto_mirror_springs.html')

def flat_strip_springs(request):
    return render(request, 'springs/products/flat_strip_springs.html')

def dies_springs(request):
    return render(request, 'springs/products/dies_springs.html')

def extension_springs(request):
    return render(request, 'springs/products/extension_springs.html')

def valve_springs(request):
    return render(request, 'springs/products/valve_springs.html')

def value_added_products(request):
    return render(request, 'springs/products/value_added_products.html')


