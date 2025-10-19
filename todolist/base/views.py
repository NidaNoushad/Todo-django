from django.shortcuts import render
from rest_framework import viewsets
from .models import todo
from .serializer import todoSerializer

# Create your views here.
class Todoviewset(viewsets.ModelViewSet):
  queryset=todo.objects.all().order_by('-id')
  serializer_class=todoSerializer
  
