from django.shortcuts import render
from rest_framework import generics
from .models import Notes 
from .serializers import NotesSerializers

class NotesListCreate(generics.ListCreateAPIView):
  queryset = Notes.objects.all()
  serializer_class = NotesSerializers

class NotesRetrieveUpdateDestroy(generics.RetrieveUpdateDestroyAPIView):
    queryset = Notes.objects.all()
    serializer_class = NotesSerializers
    lookup_field = 'pk'

