from django.urls import include, path
from .views import *

# For App2 application
urlpatterns = [
    path('',home, name='home')
]

