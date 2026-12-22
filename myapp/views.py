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

@api_view(["POST"])
def addcategory(req):
    print(req.data)
    cate_seri=CategorySerializer(data=req.data)
    print(cate_seri.is_valid())
    if cate_seri.is_valid():
        cate_seri.save()
        return Response("SAVED CATEGORY")
    return Response(cate_seri.errors)

@api_view(["POST"])
def updatecategory(req,id):
    print(req.data)
    cate_obj=Category.objects.get(id=id)
    cate_seri=CategorySerializer(data=req.data,instance=cate_obj,partial=False)
    print(cate_seri.is_valid())
    if cate_seri.is_valid():
        cate_seri.save()
        return Response("SAVED CATEGORY")
    return Response(cate_seri.errors)

@api_view(["GET"])
def allfod(request):
    fod_obj=Food.objects.all()
    fod_serializers=FodSerializer(fod_obj,many=True)
    fod_json_data=fod_serializers.data
    return Response(fod_json_data)

@api_view(["GET"])
def singlefod(req,id):
    fod_obj=Food.objects.get(id=id)
    fod_seri=FodSerializer(fod_obj,many=False)
    fod_json_data=fod_seri.data
    return Response(fod_json_data)

@api_view(["DELETE"])
def deletefod(req,id):
    x=Food.objects.get(id=id)
    x.delete()
    return Response("DELETE SUCCESS")

@api_view(["POST"])
def addfod(req):
    print(req.data)
    fod_seri=FodSerializer(data=req.data)
    print(fod_seri.is_valid())
    if fod_seri.is_valid():
        fod_seri.save()
        return Response("SAVED FOOD")
    return Response(fod_seri.errors)

@api_view(["POST"])
def updatefod(req,id):
    print(req.data)
    fod_obj=Food.objects.get(id=id)
    fod_seri=CategorySerializer(data=req.data,instance=fod_obj,partial=False)
    print(fod_seri.is_valid())
    if fod_seri.is_valid():
        fod_seri.save()
        return Response("SAVED FOOD")
    return Response(fod_seri.errors)