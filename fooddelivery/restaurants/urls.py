from django.urls import path
from . import views

app_name = 'restaurants'

urlpatterns = [
    path('', views.home, name='home'),
    path('restaurant/<int:pk>/', views.restaurant_detail, name='detail'),
]
