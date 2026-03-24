
from django.urls import path
from . import views

# localhost:800/Rakii
# localhost:800/Rakii/order
urlpatterns = [
    path('',views.all_Rakii, name='all_Rakii'),
    
]