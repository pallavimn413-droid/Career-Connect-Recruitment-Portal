"""
URL configuration for careerconnect project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from accounts.views import register, user_login, dashboard, user_logout,create_profile,view_profile,edit_profile,create_recruiter_profile,create_job,view_jobs,apply_job,view_applicants,my_applications
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('register/', register, name='register'),
    path('login/', user_login, name='login'),
    path('dashboard/', dashboard, name='dashboard'),
    path('logout/', user_logout, name='logout'),
    path('create-profile/', create_profile, name='create_profile'),
    path('profile/', view_profile, name='profile'),
    path('edit-profile/', edit_profile, name='edit_profile'),
    path('create-recruiter-profile/', create_recruiter_profile, name='create_recruiter_profile'),
    path('create-job/', create_job, name='create_job'),
    path('jobs/', view_jobs, name='view_jobs'),
    path('apply-job/<int:job_id>/', apply_job, name='apply_job'),
    path('view-applicants/', view_applicants, name='view_applicants'),
    path('my-applications/', my_applications, name='my_applications'),
]

if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )
