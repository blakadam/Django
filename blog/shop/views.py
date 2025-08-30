from django.shortcuts import render
from .models import *
from django.shortcuts import get_object_or_404

# Create your views here.

# def hom(request):
#     return render(request, 'hom.html')

def home(request):
    post=Post.objects.filter(status='p')
    context = {
     'post':post
    }
    return render(request , 'home.html' , context)

def singlepost(request ,slug):
     post = get_object_or_404(Post , status='p' , slug=slug)
     context = {
          'post':post
     }
     return render(request ,'singlepost.html' , context)

def post(request):
    return render(request ,'contact.html' )

def contact(request):
    if request.method == 'POST':

        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        message = request.POST.get('message')

        Contact.objects.create(name= name , email = email , phone = phone , message =message)
    return render(request,'contact.html')

def about(request):
    return render(request ,'about.html' )

def index(request):
    post = Post.objects.filter(status = 'p').order_by('-publish')
    context = {
        'post':post
    }
    return render(request ,'index.html' , context)

def singlepost(request , slug):
    post = get_object_or_404(Post,status = 'p' , slug=slug)
    context = {
        'post':post
    }
    return render(request ,'post.html' , context)
