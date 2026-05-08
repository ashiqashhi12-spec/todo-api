from django.shortcuts import render
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .serializers import todoSeralizer
from .models import todo
# Create your views here.
class ToDoViewSet(viewsets.ModelViewSet):
    queryset = todo.objects.all()
    serializer_class = todoSeralizer
    permission_class =[IsAuthenticated]
