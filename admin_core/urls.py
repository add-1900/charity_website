from django.urls import path
from . import views
from django.contrib.auth import views as auth_views
from .forms import LoginForm

app_name = 'admin_core'

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('gallery', views.gallery, name='gallery'),
    path('message', views.message, name='message'),
    path('bank', views.bank, name='bank'),
    path('login', auth_views.LoginView.as_view(template_name='admin_core/login.html', authentication_form = LoginForm), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
]



