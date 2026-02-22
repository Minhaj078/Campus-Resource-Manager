from django.urls import path
from . import views

urlpatterns = [
    path('', views.block_list, name='block_list'),
    path('<int:pk>/', views.block_detail, name='block_detail'),
    path('create/', views.block_create, name='block_create'),
    path('<int:pk>/edit/', views.block_edit, name='block_edit'),
    path('<int:pk>/delete/', views.block_delete, name='block_delete'),
]
