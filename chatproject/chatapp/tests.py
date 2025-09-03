from django.test import TestCase
from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from django.contrib.auth.models import User
from django.contrib.auth.models import AbstractUser
from django.contrib.auth import authenticate, login, logout
from .models import Room , message
from rest_framework.permissions import IsAuthenticated
from .models import*

# Create your tests here.
class SignupAPI(APIView):
    def post(self, request):
        
        phone= request.data.get('phone_number')
        username= request.data.get('username')
        password= request.data.get('password')
        
        if not username or not password:
            return Response({"MESSAGE": "ALREADY USERNAME EXISTS"}, status=400)

        if User.objects.filter(phone=phone).exists():
            return Response({"MESSAGE": "ALREADY EMAIL EXISTS"}, status=400)


        user = User.objects.create(username=username, password=password)
        user1= customUser.objects.create(user=user,phone_number=phone_number)
        return Response({"MESSAGE": "SUCCESSFULLY USER CREATED"}, status=201)


class Login(APIView):
    def post(self, request):
        phone= request.data.get('phone')
        password= request.data.get('password')

        if not phone or not password:
           return Response([f"error"])

        if phone:
         userobj= customUser.objects.get(phone_number=phone)
         user1= userobj.User
         username=user1.username

        user=authenticate(username = username, passsword=password)
        if user is not None:
          login(request, user)
          return Response("Succesfully Login")
        return Response({"ERROR":"INVALID CREDENTIAL"}, status=400)