from django.contrib import admin
from django.urls import path
from .views import PrintHello

urlpatterns = [
    path('hello/',PrintHello ),
]
