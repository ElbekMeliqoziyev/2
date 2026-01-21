from django.urls import path
from .views import MovieListApiView, MovieDetailApiView

urlpatterns = [
    path('api/movie/', MovieListApiView.as_view(), name='movie-list'),
    path('api/movie/<int:movie_id>/', MovieDetailApiView.as_view(), name='movie-detail'),
]