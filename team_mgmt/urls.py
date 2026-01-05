# team_mgmt/urls.py (The project-level file)

from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from coach import views

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # 🎯 AUTH PATHS AT ROOT LEVEL (These are the ONLY place they should be defined)
    path('', views.landing_page, name='landing_page'), 
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', auth_views.LogoutView.as_view(next_page='landing_page'), name='logout'),

    # Password Reset Paths
    path('password-reset/', auth_views.PasswordResetView.as_view(template_name='auth/password_reset_form.html'), name='password_reset'),
    path('password-reset/done/', auth_views.PasswordResetDoneView.as_view(template_name='auth/password_reset_done.html'), name='password_reset_done'),
    path('password-reset-confirm/<uidb64>/<token>/', auth_views.PasswordResetConfirmView.as_view(template_name='auth/password_reset_confirm.html'), name='password_reset_confirm'),
    path('password-reset-complete/', auth_views.PasswordResetCompleteView.as_view(template_name='auth/password_reset_complete.html'), name='password_reset_complete'),
    
    # 🔗 APPLICATION PATHS (Includes all non-auth paths under the /coach/ prefix)
    path('coach/', include('coach.urls')),
]