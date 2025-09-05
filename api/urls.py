from django.urls import path
from . import views

urlpatterns = [
  path('', views.NotesListCreate.as_view(), name='notes-view-create'),
  path('<int:pk>/', views.NotesRetrieveUpdateDestroy.as_view(), name='update'),
]