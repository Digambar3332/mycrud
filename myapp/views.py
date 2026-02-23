from django.shortcuts import render
from .models import *
from .serializers import *
from rest_framework import generics,viewsets
# Create your views here.

class ListTodo(viewsets.ModelViewSet):
    queryset=Contact.objects.all()
    serializer_class=ContactSerializer

    class DetailTado(generics.RetrieveUpdateDestroyAPIView):
        queryset=Contact.objects.all()
        serializer_class=ContactSerializer