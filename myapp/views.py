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

@api_view(["GET"])
def singlecategory(req,id):
    cate_obj=Category.objects.get(id=id)
    cate_seri=CategorySerializer(cate_obj,many=False)
    cate_json_data=cate_seri.data
    return Response(cate_json_data)

@api_view(["DELETE"])
def deletecate(req,id):
    x=Category.objects.get(id=id)
    x.delete()
    return Response("DELETE SUCCESS")

