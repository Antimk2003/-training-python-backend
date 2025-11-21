from django.shortcuts import render
from django.http import HttpResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import generics
from .models import UserProfile
from .serializers import UserProfileSerializer



class UserProfileListCreateAPI(generics.ListCreateAPIView):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileSerializer

@api_view(['GET'])
def hardcoded_user(request):
    return Response({
        "id": 1,
        "username": "john_doe",
        "email": "john@example.com",
        "is_active": True
    })

def hello (request):
    return HttpResponse("hello")


