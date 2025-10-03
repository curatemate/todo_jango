from django.contrib import admin
from django.urls import path, include
from tdo import views   # import your app views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('home/', include('tdo.urls')),
    path('', views.index, name='home')  # Set the root URL to the index view
]
