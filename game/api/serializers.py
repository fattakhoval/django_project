from rest_framework import serializers
from game.models import CustomUser, CustomTask

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = ['id', 'username', 'email', 'score', 'level']

class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomTask
        fields = ['id', 'text', 'done', "user"]