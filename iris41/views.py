from django.http import HttpResponse
from django.shortcuts import render
from django.conf import settings
import pickle
import os
model_path = os.path.join(settings.BASE_DIR, "decesionTree (1).pkl")

with open(model_path, "rb") as file:
    model = pickle.load(file)

def home(request):
    if request.method =="POST":
        sepal_length = request.POST['sepal_length']
        sepal_width = request.POST['sepal_width']
        petal_length = request.POST['petal_length']
        petal_width = request.POST['petal_width']
         
        print(sepal_length)
        print(sepal_width)
        print(petal_length)
        print(petal_width)

        pred = model.predict([[sepal_length, sepal_width, petal_length, petal_length,]])

    

    return render(request, "index.html" {"prediction":pred})

def home(request):
    return HttpResponse("This is Home Page")

def about(request):
    return HttpResponse("This is About Page")


def contact(request):
    return HttpResponse("This Contact Page")