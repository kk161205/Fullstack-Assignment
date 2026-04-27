from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', auth_views.LoginView.as_view(template_name='portal/login.html'), name='login'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('fill-form/', views.fill_exam_form, name='fill_form'),
    path('logout/', views.logout_view, name='logout'),
]
