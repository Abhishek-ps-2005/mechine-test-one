from rest_framework import serializers
from .models import Category,Food

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model=Category
        field="__all__"

class FodSerializer(serializers.ModelSerializer):
    class Meta:
        model=Food
        field="__all__"