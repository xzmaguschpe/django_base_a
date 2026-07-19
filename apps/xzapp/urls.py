from django.urls import path
from . import views

urlpatterns = [
    path("m", views.moin),
    path("1", views.p1),
    path("2", views.p2),
    path("io", views.io),
    path("", views.isou),
    path("u", views.isou),
    path("i", views.info_create, name='info_create'),
    path("s", views.get_infos, name='show_infos'),
    
    
    ]