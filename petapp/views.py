from django.urls import reverse_lazy 
from django.views.generic import ( 
    ListView,
    CreateView,
    UpdateView,
    DeleteView
) 

from .models import Petshop 
from .forms import PetshopForm 
class PetListView(ListView): 
    model = Petshop 
    template_name = 'list.html' 
    context_object_name = 'pets' 

class PetCreateView(CreateView): 
    model = Petshop 
    form_class = PetshopForm 
    template_name = 'add.html' 
    success_url = reverse_lazy('pet_list') 

class PetUpdateView(UpdateView): 
    model = Petshop 
    form_class = PetshopForm 
    template_name = 'edit.html' 
    success_url = reverse_lazy('pet_list') 

class PetDeleteView(DeleteView): 
    model = Petshop 
    template_name = 'delete.html' 
    success_url = reverse_lazy('pet_list') 