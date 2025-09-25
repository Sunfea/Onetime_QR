from django.shortcuts import render
from scanner.models import genQrModel
# Create your views here.

def home(req):
    data = genQrModel.objects.all()
    return render(req, "home.html", {'data': data})