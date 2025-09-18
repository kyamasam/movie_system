from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from apps.users.models import User
# from apps.users.serializers.user_serializer import UserSerializer
from rest_framework.views import APIView
import json

from apps.users.serializers import UsersSerializer

class ListUsers(APIView):
    def get(self, request):
        # model
        users = User.objects.all()
        # serializer
        users_serializer = UsersSerializer(users, many=True)
        # return response
        return Response(users_serializer.data)
    
    def post(self, request):
        pass
    
class UsersDetail(APIView):
    def get(self, request, pk):
        # model
        user = User.objects.get(pk=pk)
        # serializer
        users_serializer = UsersSerializer(user)
        # return response
        return Response(users_serializer.data)
    
    def put(self, request, pk, format=None):
        pass
    
    def patch(self, request, pk, format=None):
            pass

    def delete(self, request, pk, format=None):
       pass