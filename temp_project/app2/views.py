from django.shortcuts import render

# Create your views here.
def home(request):
    #simple route to go to the main page.
    return render(request,"index.html")