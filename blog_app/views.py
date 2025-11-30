# blog_app/views.py

from django.shortcuts import render

def home(request):
  
    return render(request, 'blog_app/index.html', {'title': 'Головна сторінка Блогу'})