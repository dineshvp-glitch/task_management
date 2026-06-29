from django.contrib.auth import get_user_model

from rest_framework import generics, permissions
from rest_framework.response import Response
from rest_framework.views import APIView

from projects.models import Project
from tasks.models import Task

from .serializers import (
    RegisterSerializer,
    ProjectSerializer,
    TaskSerializer,
)

User = get_user_model()


# ======================================================
# AUTHENTICATION API
# ======================================================

class RegisterAPIView(generics.CreateAPIView):

    queryset = User.objects.all()

    serializer_class = RegisterSerializer

    permission_classes = [
        permissions.AllowAny,
    ]


class ProfileAPIView(APIView):

    permission_classes = [
        permissions.IsAuthenticated,
    ]

    def get(self, request):

        return Response({

            "id": request.user.id,

            "username": request.user.username,

            "full_name": request.user.full_name,

            "email": request.user.email,

            "phone": request.user.phone,

            "is_staff": request.user.is_staff,

            "is_superuser": request.user.is_superuser,

        })


# ======================================================
# PROJECT API
# ======================================================

class ProjectListCreateAPIView(
    generics.ListCreateAPIView
):

    queryset = Project.objects.all()

    serializer_class = ProjectSerializer

    permission_classes = [
        permissions.IsAuthenticated,
    ]


class ProjectRetrieveUpdateDestroyAPIView(
    generics.RetrieveUpdateDestroyAPIView
):

    queryset = Project.objects.all()

    serializer_class = ProjectSerializer

    permission_classes = [
        permissions.IsAuthenticated,
    ]


# ======================================================
# TASK API
# ======================================================

class TaskListCreateAPIView(
    generics.ListCreateAPIView
):

    queryset = Task.objects.all()

    serializer_class = TaskSerializer

    permission_classes = [
        permissions.IsAuthenticated,
    ]


class TaskRetrieveUpdateDestroyAPIView(
    generics.RetrieveUpdateDestroyAPIView
):

    queryset = Task.objects.all()

    serializer_class = TaskSerializer

    permission_classes = [
        permissions.IsAuthenticated,
    ]