from django.urls import path 
from .views import *  
urlpatterns = [    
    path('', PetListView.as_view(), name='pet_list'),     
    path('add/', PetCreateView.as_view(), name='pet_add'),     
    
    path('edit/<int:pk>/',         
        PetUpdateView.as_view(),         
        name='pet_edit'),     
    path('delete/<int:pk>/',         
        PetDeleteView.as_view(),         
        name='pet_delete'), 
    ] 