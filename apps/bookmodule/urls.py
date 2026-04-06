from django.urls import path
from . import views

urlpatterns = [
    path('simple/query', views.simple_query),
    path('complex/query', views.complex_query),
]