from django.shortcuts import render

# Create your views here.
def all_Rakii(request):
    return render(request, 'Rakii/all_Rakii.html')
