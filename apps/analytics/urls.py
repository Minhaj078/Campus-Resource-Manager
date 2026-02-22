from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('capacity/', views.capacity_analysis, name='capacity_analysis'),
    path('workload/', views.workload_analysis, name='workload_analysis'),
    path('api/block-utilization/', views.api_block_utilization, name='api_block_utilization'),
    path('api/faculty-workload/', views.api_faculty_workload, name='api_faculty_workload'),
    path('api/enrollment-stats/', views.api_enrollment_stats, name='api_enrollment_stats'),
    path('api/department-stats/', views.api_department_stats, name='api_department_stats'),
]
