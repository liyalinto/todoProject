from .serializer import TaskSerializer
from .models import Task
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

class TaskListAPIView(APIView):
    def get(self,request):
        task=Task.objects.all()
        serializer=TaskSerializer(task,many=True)
        return Response(serializer.data)

class TaskCreateAPIView(APIView):
    def post(self,request):
        serializer=TaskSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
class TaskRetrieveAPIView(APIView):
    def get(self,request,pk):
        try:
            task=Task.objects.get(pk=pk)
        except Task.DoesNotExist:
            return Response({"error":"DoesnotExist"},status=status.HTTP_404_NOT_FOUND)
        serializer=TaskSerializer(task)
        return Response(serializer.data)
    
class TaskUpdateAPIView(APIView):
    def put(self,request,pk):
        try:
            task=Task.objects.get(pk=pk)
        except Task.DoesNotExist:
            return Response({"error":"DoesnotExist"},status=status.HTTP_404_NOT_FOUND)
        serializer=TaskSerializer(task,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

class TaskDeleteAPIView(APIView):
    def delete(self,request,pk):
        try:
            task=Task.objects.get(pk=pk)
        except Task.DoesNotExist:
            return Response({"error":"student not found"},status=status.HTTP_404_NOT_FOUND)
        task.delete()
        return Response({"message":"deleted"}, status=staticmethod.HTTP_204_NO_CONTENT)