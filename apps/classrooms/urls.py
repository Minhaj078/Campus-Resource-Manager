from django.urls import path
from . import views

urlpatterns = [
    path('', views.classroom_list, name='classroom_list'),
    path('<int:pk>/', views.classroom_detail, name='classroom_detail'),
    path('create/', views.classroom_create, name='classroom_create'),
    path('<int:pk>/edit/', views.classroom_edit, name='classroom_edit'),
    path('<int:pk>/delete/', views.classroom_delete, name='classroom_delete'),
    path('<int:classroom_pk>/schedule/add/', views.schedule_add, name='schedule_add'),
    path('schedule/<int:pk>/delete/', views.schedule_delete, name='schedule_delete'),
]
