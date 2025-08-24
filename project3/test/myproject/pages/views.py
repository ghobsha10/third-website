from django.shortcuts import render

# Create your views here.
x={'name' : "ali",'age': 21}
def index(request):
    return render(request, 'webs/index.html',x)

