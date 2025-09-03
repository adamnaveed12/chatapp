# backend 
from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from django.contrib.auth.models import User
from django.contrib.auth.models import AbstractUser
from django.contrib.auth import authenticate, login, logout
from .models import Room , message
from rest_framework.permissions import IsAuthenticated
from .models import*

class SignupApi(APIView):
    def post(self , request):
        username=request.data.get('username')
        email=request.data.get('email')
        password=request.data.get('password')
    # agr username name exist krta hoga to skip hojaega
        if not username or not password or not email:
            return Response({'ERROR':'YOU NOT ADD USERNAME, PASSWORD AND EMAIL'} , status=400)
        
    # user is table object is file to filter username of user exist or not   
        if User.objects.filter(username=username).exists():
            return Response({'MESSAGE':'Already USERNAME exists'} , status=400)
    # user is table object is file to filter email of user exist or not
        if User.objects.filter(email=email).exists():
            return Response({'MESSAGE':'Already EMAIL exists'} , status=400)
    # obj call kryga model ko (User) or objects mai hota h createuser
        user=User.objects.create_user(username=username, password=password, email=email)
        return Response({'MESSAGE':'SUCCESSFULLY CREATED USER'}, status=201)
    
class LoginAPI(APIView):
    def post(self, request):
        # {
        #     "username" : "umer",
        #     "password" : "123456"
        # }
        username_or_email=request.data.get('username')
        password=request.data.get('password')
        
        if not username_or_email or not password:
            return Response({"ERROR" : "YOU NOT ADD USERNAME AND PASSWORD AND EMAIL"} , status=400)
        
        if '@' in username_or_email:
            user_obj=User.objects.get(email=username_or_email)
            username=user_obj.username
        else:
            username=username_or_email
        
        user=authenticate(username=username , password=password)
        if user is not None :
            login(request ,user)
            return Response({"MESSAGE" : "SUCCESSFULLY USER LOGIN"} , status=200)
        return Response({"ERROR" : "INVALID CREDENTIAL"} , status=400)
    

class CheckLogin(APIView):
    def get(self , request):
        if request.user.is_authenticated:
            return Response({"Logged_in":True})
        return Response({"Logged_in":False})  
    
class GetALLUser(APIView):
    permission_classes = [IsAuthenticated]
    def get(self , request):
        user=User.objects.exclude(id=request.user.id).exclude(is_superuser=True)
        data=[{"id":u.id, "username":u.username} for u in user]
        return Response(data)
    
class CreatePrivateRoom(APIView):
    permission_classes=[IsAuthenticated]
    def post (self , request):
        other_user_id=request.data.get('user_id')
        if not other_user_id:
            return Response({"ERROR":"THE USER ID IS NOT FOUND"},status=400)
        
        users_id=sorted([request.user.id , other_user_id])
        room_name=f"{users_id[0]}_{users_id[1]}"
        
        room, created=Room.objects.get_or_create(
        name=room_name ,
        defaults={'created_by': request.user}
        )
        return Response({"room":{"id" :room.id , "room_name": room.name}}, status=201)
    
class PostMessage(APIView):
    permission_classes =[IsAuthenticated]
    def post(self, request):
        room_id=request.data.get('room_id')
        text=request.data.get('text')
        
        if not room or not text : 
            return Response({"ERROR": "The room or text is not available"}, stataus=400)
        
        room=Room.objects.get(id=room_id)
        data=Message.objects.create(room=room , sender=request.user , text=text)
        serializer= MessageSerializers(data)
        return Response({serializer.data})
    
class GetMessage(APIView):
    permission_classes = [IsAuthenticated]
    def get(self , request , roomid):
        if not roomid:
            return Response({"ERROR" : "ID IS NOT GIVEN"}, status=400) 
        message=Message.objects.filter(room=roomid).order_by('timestamp')
        serializers=MessageSerializers(message , many=True)
        return Response(serializers.data)
        



    
        
        

            