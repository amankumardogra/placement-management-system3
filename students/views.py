
from django.shortcuts import render
from .models import Student
def dashboard(request):
 return render(request,'students/dashboard.html')
