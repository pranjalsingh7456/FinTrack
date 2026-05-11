from django.urls import path
from . import views

app_name = "transactions"

urlpatterns = [
    path('', views.transaction_list, name='list'),
    path('<int:id>/', views.transaction_detail, name='detail'),
]