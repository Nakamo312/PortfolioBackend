

from rest_framework import serializers

from .models import Project
from django.contrib.auth import get_user_model
from django.contrib.auth.hashers import make_password, check_password

class ProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = ('id', 'name', 'description', 'source_url', 'demo_url')

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = get_user_model()
        fields = ('id', 'username', 'email', 'password')
        extra_kwargs = {'password' : {'write_only': True, 'required': True}}
    def create(self, validated_data):
        password = validated_data.pop('password')
        user = get_user_model().objects.create(
            **validated_data,
            password = make_password(password)
        )
        return user