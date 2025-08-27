from django.urls import path
from . import views

urlpatterns = [
    path('add/', views.profile_view, name='profile_add'),
    path('list/', views.profile_list, name='profile_list'),
]
