from rest_framework.routers import DefaultRouter
from django.urls import path, include

from apps.users.views.user_view import ListUsers, UsersDetail

user_router = DefaultRouter()

urlpatterns = [
    path('users/', ListUsers.as_view(), name="list-users"),
    path('users/<int:pk>', UsersDetail.as_view(), name="single-user"),
]
urlpatterns += user_router.urls
