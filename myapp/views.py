from django.shortcuts import render

# Create your views here.
from .models import Food,Category
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import CategorySerializer,FodSerializer
