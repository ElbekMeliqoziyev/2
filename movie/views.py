from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.exceptions import NotFound

from .models import Movie
from .serializers import MovieSerializer

class MovieListApiView(APIView):
    def post(self, request):
        serializer = MovieSerializer(data = request.data)
        serializer.is_valid(raise_exception = True)
        serializer.save()
        return Response(data = serializer.data, status=201)
    
    def get(self, request):
        movies = Movie.objects.all()
        serializers = MovieSerializer(movies, many=True)
        return Response(data = serializers.data, status=204)
    
class MovieDetailApiView(APIView):
    def get_movie(self, movie_id):
        try:
            movie = Movie.objects.get(pk = movie_id)
        except Movie.DoesNotExist:
            raise NotFound(detail="Topilmadi")
        return movie

    def get(self, request, movie_id):
        movie = self.get_movie(movie_id)
        serializer = MovieSerializer(movie)
        return Response(data = serializer.data, status=200)
    
    def put(self, request, movie_id):
        movie = self.get_movie(movie_id)
        serializer = MovieSerializer(movie, data = request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=204)
    
    def patch(self, request, movie_id):
        movie = self.get_movie(movie_id)
        serializer = MovieSerializer(movie, data = request.data, partial = True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=204)

    
    def delete(self, request, movie_id):
        movie = self.get_movie(movie_id)
        movie.delete()
        return Response(data= {"message":"Object muvofiqiyatli o'chib ketti"}, status=200)
    
    

     