from rest_framework import viewsets
from ..models import CustomUser, CustomTask
from .serializers import UserSerializer, TaskSerializer

class UsersViewSet(viewsets.ModelViewSet):
    queryset = CustomUser.objects.all()
    serializer_class = UserSerializer

class TasksViewSet(viewsets.ModelViewSet):
    queryset = CustomTask.objects.all()
    serializer_class = TaskSerializer