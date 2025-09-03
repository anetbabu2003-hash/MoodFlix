from django.urls import path
from . import views

urlpatterns = [
    path('', views.login_view, name='login'),              # http://127.0.0.1:8000/
    path('index/', views.index, name='index'),   # http://127.0.0.1:8000/login/
    path('signup/', views.signup_view, name='signup'),# http://127.0.0.1:8000/signup/
    path('adminpage/', views.admin_page, name='adminpage'), # http://127.0.0.1:8000/adminpage/
    path('block_user/<int:user_id>/', views.block_user, name='block_user'),
    path('unblock_user/<int:user_id>/', views.unblock_user, name='unblock_user'),
]
