from rest_framework import serializers
from .models import Category,Food

class CategorySerializer(serializers.ModelSerializer):
    meta :Category
    field: '__all__'