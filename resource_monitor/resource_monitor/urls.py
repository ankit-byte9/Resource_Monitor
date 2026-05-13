from django.contrib import admin
from django.urls import path
from django.contrib.auth import views as auth_views
from core import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.dashboard, name='dashboard'),
    path('add/', views.add_resource, name='add_resource'),
    path('capture/', views.capture_metrics, name='capture_metrics'),
    path('delete/<int:pk>/', views.delete_resource, name='delete_resource'),
    path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(http_method_names=['get', 'post', 'options']), name='logout'),
]