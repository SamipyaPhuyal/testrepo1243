from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Apple
from .serializers import FruitSerializer

class AppleListView(APIView):
    def get(self,request):
        list=Apple.objects.all()
        serializer=FruitSerializer(list,many=True)
        return Response(serializer.data)
    def post(self,request):
       serializer=FruitSerializer(data=request.data)
       serializer.is_valid(raise_exception=True)
       serializer.save()
       return Response(serializer.validated_data)
    
    def patch(self,request):
        serializer=FruitSerializer(data=request.data)
        serializer.save()
        return Response(serializer.validated_data)