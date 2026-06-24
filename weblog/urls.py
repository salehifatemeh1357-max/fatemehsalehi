from django.urls import path
from . import views  # اینجا views تعریف می‌شود

urlpatterns = [
    path('', views.home, name='home'),
    path('search/', views.search, name='search'),
    path('post/<int:id>/', views.detail, name='detail'),
]