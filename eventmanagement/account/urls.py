from django.urls import path

from . import views

# app_name = 'account'

urlpatterns = [
    path('', views.LoginView.as_view(), name='index'), # http://127.0.0.1:8000/
    # path('account/', views.login, name='login'),
]