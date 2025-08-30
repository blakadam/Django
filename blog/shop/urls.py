from django.urls import path 
from .views import *


app_name ='shop'


urlpatterns = [
    path('home/' ,home ,name='home'),
    path('index/',index , name='index'),
    path('post/',post , name='post'),
    path('contact/',contact , name='contact'),
    path('about/',about , name='about'),

    path('singlepost/<slug:slug>' , singlepost , name='singlepost')
]