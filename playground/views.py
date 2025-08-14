from django.shortcuts import render

# Create your views here.
# This is a request handler (Gets a request and returns a response).


def calculate():
    x = 1
    y = 2
    z = x + y
    return z


def say_hello(request):
    x = calculate()
    return render(request, 'hello.html', {'name': 'Mosh'})
