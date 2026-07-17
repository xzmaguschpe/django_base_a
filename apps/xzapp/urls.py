from django.urls import path
from . import views

urlpatterns = [
    path("m", views.moin),
    path("", views.p1),
    path("2", views.p2),
    
    ]