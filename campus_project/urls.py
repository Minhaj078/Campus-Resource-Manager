from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.auth import views as auth_views
from django.shortcuts import redirect

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('apps.analytics.urls')),
    path('blocks/', include('apps.blocks.urls')),
    path('classrooms/', include('apps.classrooms.urls')),
    path('courses/', include('apps.courses.urls')),
    path('faculty/', include('apps.faculty.urls')),
    path('students/', include('apps.students.urls')),
    path('auth/login/', auth_views.LoginView.as_view(template_name='base/login.html'), name='login'),
    path('auth/logout/', auth_views.LogoutView.as_view(), name='logout'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
