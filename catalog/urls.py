from django.urls import path, register_converter
from . import views
from .converters import FourDigitYearConverter

register_converter(FourDigitYearConverter, 'year4')

urlpatterns = [
    path('', views.home, name='home'),
    path('genres/', views.genres_list, name='genres'),
    path('genres/<slug:genre_slug>/', views.genre_detail, name='genre_detail'),
    path('genres/<slug:genre_slug>/<int:album_id>/', views.album_detail, name='album_detail'),
    path('archive/<year4:year>/', views.archive_by_year, name='archive'),
]