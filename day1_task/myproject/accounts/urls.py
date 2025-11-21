from django.urls import path
from .views import hello
from .views import UserProfileListCreateAPI

urlpatterns = [
    path('users/', UserProfileListCreateAPI.as_view(), name='user-list-create'),
    path('hello/', hello, name='hello'),

]