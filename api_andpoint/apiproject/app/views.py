from django.shortcuts import render
from django.http import JsonResponse
from .models import UserProfile
from rest_framework import serializers

# Create your views here.


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile  
        fields = '__all__'

def users_list(request):
    users = UserProfile.objects.all()
    serializer = UserSerializer(users, many=True)
    return JsonResponse(serializer.data, safe=False) 
