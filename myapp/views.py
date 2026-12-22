from django.shortcuts import render

# Create your views here.
from .models import Food,Category
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import CategorySerializer,FodSerializer

@api_view(["GET"])
def allcategory(request):
    category_obj=Category.objects.all()
    category_serializers=CategorySerializer(category_obj,many=True)
    category_json_data=category_serializers.data
    return Response(category_json_data)