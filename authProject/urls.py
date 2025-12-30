from django.contrib import admin
from django.urls import path, include
from authApp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('authApp.urls')),
    path('', views.home_view, name='home'),
]