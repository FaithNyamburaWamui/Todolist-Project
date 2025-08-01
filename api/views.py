from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework import status
from rest_framework.response import Response
from .serializers import CategorySerializer
from category.models import Category
from .serializers import TaskSerializer
from task.models import Task
from .serializers import UserProfileSerializer
from userprofile.models import UserProfile

# Create your views here.

class CategoryListView(APIView):
    def get(self, request):
        categorys = Category.objects.all()
        serializer = CategorySerializer(categorys, many = True)

        return Response(serializer.data)
    
    def post(self, request):
        serializer = CategorySerializer(data =request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status = status.HTTP_201_CREATED)
        else:
            return Response(serializer.errors, status= status.HTTP_400_BAD_REQUEST)
        
class CategoryDetailView(APIView):
    def get(self, request, id):
        try:
            category = Category.objects.get(id = id)
        except Category.DoesNotExist:
            return Response({'error': f'Category with id {id} not found'}, status=status.HTTP_404_NOT_FOUND)
        serializer = CategorySerializer(category)
        return Response(serializer.data)
    
    def put(self, request, id):
        try:
            category = Category.objects.get(id = id)
        except Category.DoesNotExist:
            return Response({'error': f'Category with id {id} not found'}, status=status.HTTP_404_NOT_FOUND)
        
        serializer = CategorySerializer(category, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
    def delete(self, request, id, format=None):
        try:
            category = Category.objects.get(id = id)
        except Category.DoesNotExist:
            return Response(status=status.HTTP_404_NOT_FOUND)
        category.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    
    
class TaskListView(APIView):
    def get(self, request):
        tasks = Task.objects.all()
        serializer = TaskSerializer(tasks, many = True)

        return Response(serializer.data)
    
    def post(self, request):
        serializer = TaskSerializer(data =request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status = status.HTTP_201_CREATED)
        else:
            return Response(serializer.errors, status= status.HTTP_400_BAD_REQUEST)
        
class TaskDetailView(APIView):
    def get(self, request, id):
        try:
            task = Task.objects.get(id = id)
        except Task.DoesNotExist:
            return Response({'error': f'Task with id {id} not found'}, status=status.HTTP_404_NOT_FOUND)
        serializer = TaskSerializer(task)
        return Response(serializer.data)
    
    def put(self, request, id):
        try:
            task = Task.objects.get(id = id)
        except Task.DoesNotExist:
            return Response({'error': f'Task with id {id} not found'}, status=status.HTTP_404_NOT_FOUND)
        
        serializer = TaskSerializer(task, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
    def delete(self, request, id, format=None):
        try:
            task = Task.objects.get(id = id)
        except Task.DoesNotExist:
            return Response(status=status.HTTP_404_NOT_FOUND)
        task.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    

    
class UserListView(APIView):
    def get(self, request):
        userprofiles = UserProfile.objects.all()
        serializer = UserProfileSerializer(userprofiles, many = True)

        return Response(serializer.data)
    
    def post(self, request):
        serializer = UserProfileSerializer(data =request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status = status.HTTP_201_CREATED)
        else:
            return Response(serializer.errors, status= status.HTTP_400_BAD_REQUEST)
        
class UserDetailView(APIView):
    def get(self, request, id):
        try:
            userprofile = UserProfile.objects.get(id = id)
        except UserProfile.DoesNotExist:
            return Response({'error': f'Userprofile with id {id} not found'}, status=status.HTTP_404_NOT_FOUND)
        serializer = UserProfileSerializer(userprofile)
        return Response(serializer.data)
    
    def put(self, request, id):
        try:
            userprofile = UserProfile.objects.get(id = id)
        except UserProfile.DoesNotExist:
            return Response({'error': f'Userprofile with id {id} not found'}, status=status.HTTP_404_NOT_FOUND)
        
        serializer = UserProfileSerializer(userprofile, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
    def delete(self, request, id, format=None):
        try:
            userprofile = UserProfile.objects.get(id = id)
        except UserProfile.DoesNotExist:
            return Response(status=status.HTTP_404_NOT_FOUND)
        userprofile.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)