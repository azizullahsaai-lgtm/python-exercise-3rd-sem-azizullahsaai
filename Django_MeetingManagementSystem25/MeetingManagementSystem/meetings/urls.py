from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('meetings/', views.meeting_list, name='meeting_list'),
    path('meetings/<int:pk>/', views.meeting_detail, name='meeting_detail'),
]
