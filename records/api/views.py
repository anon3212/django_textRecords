from django.shortcuts import render
from .serializers import *
from rest_framework import permissions, status
from rest_framework.views import APIView
from rest_framework.response import Response
# Create your views here.

class CreateRecordsView(APIView):
    permission_classes = (permissions.AllowAny,)
    def post(self, request):
        data = request.data
        serializer = CreateRecordsSerializer(data=data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
class GetRecordsView(APIView):
    permission_classes = (permissions.AllowAny,)
    def get(self,request):
        records = Records.objects.all()
        serializer = ShowRecordsSerializer(records, many=True)
        return Response(serializer.data)
        
            


