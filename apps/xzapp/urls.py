from django.urls import path
from . import views

urlpatterns = [
    path("m", views.moin),
    path("1", views.p1),
    path("2", views.p2),
    path("", views.io),
    
    ]