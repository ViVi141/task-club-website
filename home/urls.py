from django.urls import path
from . import views

app_name = 'home'

urlpatterns = [
    path('', views.index, name='index'),
    path('about/', views.about, name='about'),
    path('rules/', views.rules, name='rules'),
    path('contact/', views.contact, name='contact'),
    path('recruitment/', views.recruitment, name='recruitment'),
]
