from django.urls import path
from . import views

from django.contrib.auth.views import LoginView, LogoutView

urlpatterns = [
    path('', views.movie_list, name='movie_list'),
    path('pelicula/<int:pk>/', views.movie_detail, name='movie_detail'),
    path('login/', LoginView.as_view(template_name='movies/login.html'), name='login'),
    path('logout/', LogoutView.as_view(next_page='/'), name='logout'),
    path('register/', views.register, name='register'),
]