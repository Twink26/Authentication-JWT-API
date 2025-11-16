from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView
from . import views

urlpatterns = [
    # Authentication endpoints
    path('signup/', views.signup, name='signup'),
    path('login/', views.login, name='login'),
    path('refresh/', views.refresh_token, name='refresh_token'),
    
    # Password reset endpoints
    path('forgot-password/', views.forgot_password, name='forgot_password'),
    path('reset-password/', views.reset_password, name='reset_password'),
    
    # User profile
    path('profile/', views.profile, name='profile'),
    
    # Role-based endpoints
    path('admin/', views.admin_endpoint, name='admin_endpoint'),
    path('user/', views.user_endpoint, name='user_endpoint'),
    path('protected/', views.protected_endpoint, name='protected_endpoint'),
]

