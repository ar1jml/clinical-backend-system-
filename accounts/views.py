from django.shortcuts import render

# Create your views here.
from rest_framework import generics
from rest_framework.authtoken.views import ObtainAuthToken
from rest_framework.authtoken.serializers import AuthTokenSerializer
from rest_framework import serializers
from django.contrib.auth.models import User
from rest_framework.permissions import AllowAny
from drf_spectacular.utils import extend_schema
from .serializers import RegisterSerializer

@extend_schema(auth=[],)
class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]


class LoginSerializer(AuthTokenSerializer):
    token = serializers.CharField(read_only=True)


@extend_schema(request=LoginSerializer, responses={200: LoginSerializer}, auth=[],)
class LoginView(ObtainAuthToken):
    serializer_class = LoginSerializer
    permission_classes = [AllowAny]