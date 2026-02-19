from django.urls import path
from . import views

urlpatterns = [
    path('api/check-balance/', views.check_balance),
    path('api/deposit/', views.deposit),
    path('api/withdraw/', views.withdraw),
    path('api/create/', views.create_account),
   
    path('api/register/', views.register_api),
    path('api/login/', views.login_api),
    path('api/dashboard/', views.dashboard_api),
    path('register/', views.register_page, name='register_page'),
    path('login/', views.login_page, name='login_page'),
    path('dashboard-page/', views.dashboard_page, name='dashboard_page'),
    path('create-page/', views.create_page, name='create_page'),
    path('deposit-page/', views.deposit_page, name='deposit_page'),
    path('withdraw-page/', views.withdraw_page, name='withdraw_page'),
    path('balance-page/', views.balance_page, name='balance_page'),

]
