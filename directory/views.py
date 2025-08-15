from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request,'home.html')

def classmates(request):
    return render(request,'class.html')