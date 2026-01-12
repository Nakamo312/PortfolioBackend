from django.http import HttpResponse
from rest_framework import viewsets, permissions
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth import get_user_model
from .serializer import ProjectSerializer, UserSerializer   
from .models import Project
from django.shortcuts import render
from drf_yasg.utils import swagger_auto_schema
from django.contrib.auth.tokens import default_token_generator
from rest_framework.permissions import AllowAny, IsAdminUser
from rest_framework.authtoken.models import Token
from rest_framework.authentication import TokenAuthentication

from .perm_classes import IsOwnerOrReadonly

def home(request):
    html = f'''
        <h1>Главная страница</h1>
    '''
    return HttpResponse(html)

# def profile(request, id):
#     if id < len(portfolios):
#         data: dict =portfolios[id]
#         html = f'''
#             <h1>Профиль № {id}</h1>'''
        
#         for key in data:
#             string = f"<p><h2>{key}</b>: {data[key]}</p>"
#             html += string
#         return HttpResponse(html)



def project(request, id):
    data = Project.objects.get(id = id)
    return render(request, "projectform.html", {"project" : data})


class ProjectAPIView(viewsets.ViewSet):
    permission_classes = [permissions.IsAuthenticatedOrReadOnly, IsOwnerOrReadonly]
    def retrieve(self, request, pk):
        try:
            data = Project.objects.get(pk = pk)
            serializer = ProjectSerializer(data)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except:
            return Response(status=status.HTTP_404_NOT_FOUND)
    
    def list(self, request):
        data = Project.objects.all()
        serializer = ProjectSerializer(data, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    @swagger_auto_schema(request_body=ProjectSerializer)
    def create(self, request):
        serilizer = ProjectSerializer(data = request.data)
        if serilizer.is_valid():
            serilizer.save(owner=request.user)
            return Response(serilizer.data, status=status.HTTP_201_CREATED)
        return Response(status=status.HTTP_400_BAD_REQUEST)
    
    def destroy(self, request, pk):
        try:
            data = Project.objects.get(pk = pk)
        except:
            return Response(status=status.HTTP_404_NOT_FOUND)
        self.check_object_permissions(request, data)
        data.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    
    @swagger_auto_schema(request_body=ProjectSerializer)
    def update(self, request, pk):
        try:
            data = Project.objects.get(pk = pk)
        except:
            return Response(status=status.HTTP_404_NOT_FOUND)
        self.check_object_permissions(request, data)
        serilizer = ProjectSerializer(data, data = request.data)

        if serilizer.is_valid():
            serilizer.save()
            return Response(serilizer.data, status=status.HTTP_200_OK)
        return Response(status=status.HTTP_400_BAD_REQUEST)
    
    @swagger_auto_schema(request_body=ProjectSerializer)
    def partial_update(self, request, pk=None):
        try:
            data = Project.objects.get(pk = pk)
        except:
            return Response(status=status.HTTP_404_NOT_FOUND)
        self.check_object_permissions(request, data)
        serilizer = ProjectSerializer(data, data = request.data, partial=True)

        if serilizer.is_valid():
            serilizer.save()
            return Response(serilizer.data, status=status.HTTP_200_OK)
        return Response(status=status.HTTP_400_BAD_REQUEST)

class UserAPIView(viewsets.ViewSet):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAdminUser]

    def list(self, request):
        users = get_user_model().objects.all()
        serializer = UserSerializer(users, many=True)
        return Response(serializer.data)
    
    def retrieve(self, request, pk):
       try:
           data = get_user_model().objects.get(pk = pk)
           serializer = UserSerializer(data)
           return Response(serializer.data, status=status.HTTP_200_OK)
       except:
           return Response(status=status.HTTP_404_NOT_FOUND)
    
    def destroy(self, request, pk):
        try:
            data = get_user_model().objects.get(pk = pk)
        except:
            return Response(status=status.HTTP_404_NOT_FOUND)
        data.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

class RegisterAPIView(viewsets.ViewSet):
    authentication_classes = []
    permission_classes = [AllowAny]
    @swagger_auto_schema(request_body=UserSerializer)
    def create(self, request):
        serilizer = UserSerializer(data = request.data)
        if serilizer.is_valid():
            user = serilizer.save()
            token, created = Token.objects.get_or_create(user=user)
            return Response({'token' : token.key, 'user': serilizer.data}, status=status.HTTP_201_CREATED)
        return Response(status=status.HTTP_400_BAD_REQUEST)



