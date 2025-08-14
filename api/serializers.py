from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import Item

User = get_user_model()

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "username", "email", "is_staff", "is_superuser"]

class ItemSerializer(serializers.ModelSerializer):
    created_by = UserSerializer(read_only=True)

    class Meta:
        model = Item
        fields = ["id", "name", "description", "created_by", "created_at"]
