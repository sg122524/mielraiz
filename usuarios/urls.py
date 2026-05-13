from django.urls import path
from .views import login_view, logout_view

from .views import login_view, logout_view, dashboard, admin_dashboard
from .views import login_view, logout_view, dashboard, admin_dashboard, register_view

urlpatterns = [
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    path('dashboard/', dashboard, name='dashboard'),
    path('admin-dashboard/', admin_dashboard, name='admin_dashboard'),
    path('register/', register_view, name='register'),
]