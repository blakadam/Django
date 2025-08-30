from django.db import models
from django.utils import timezone
# Create your models here.

class Post(models.Model):
    STATUS_CHOICES = (
        ('p' , 'publish'),
        ('d' , 'draft'),
    )
    title = models.CharField(max_length=50)
    slug  = models.SlugField(max_length = 50 , unique = True)
    desc = models.TextField()
    image = models.ImageField(upload_to= 'image/')
    publish = models.DateTimeField(default=timezone.now)  
    create = models.DateTimeField(auto_now_add = True)
    update = models.DateTimeField(auto_now = True)
    status  = models.CharField(max_length=1, choices =STATUS_CHOICES)



class Contact(models.Model):
    name = models.CharField(max_length=150)
    email = models.EmailField( max_length=254)
    phone = models.CharField( max_length=11)
    message = models.TextField()

    def __str__(self):
        return self.email