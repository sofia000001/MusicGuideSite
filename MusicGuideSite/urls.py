from django.contrib import admin
from django.urls import path, include
from pages import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('catalog.urls')),
]

handler404 = views.page_not_found
handler500 = views.error_on_server