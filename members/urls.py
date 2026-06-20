from django.urls import path
from . import views

app_name = 'members'

urlpatterns = [
    path('', views.member_list, name='list'),
    path('<int:pk>/', views.member_detail, name='detail'),
    path('squads/', views.squad_list, name='squads'),
    path('ranks/', views.ranks_view, name='ranks'),
    path('activities/', views.activity_list, name='activities'),
    path('activities/<int:pk>/', views.activity_detail, name='activity_detail'),
]
