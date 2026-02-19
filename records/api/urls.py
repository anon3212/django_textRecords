from django.urls import path, include
from . import views
urlpatterns = [
    path('add', views.CreateRecordsView.as_view()),
    path('show', views.GetRecordsView.as_view()),
]