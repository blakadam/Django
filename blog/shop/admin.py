from django.contrib import admin
from .models import *
# Register your models here.
class postAdmin(admin.ModelAdmin):
    list_display = ('title', 'slug' , 'publish' , 'status')
    list_filter = ('publish' , 'status')
    search_fields = ('title' , 'desc')
    prepopulated_fields = {'slug': ('title',)}
    ordring = ['status' , 'publish']

admin.site.register(Post , postAdmin)


admin.site.register(Contact)