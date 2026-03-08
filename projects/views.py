from rest_framework import generics
from projects.models import Project
from projects.serializer import ProjectSerializer
from common.permissions.project_object import ProjectPermission
from rest_framework.permissions import IsAuthenticated
from common.permissions.role_based import IsManagerOrAdmin
class ProjectListCreateView(generics.ListCreateAPIView):
    serializer_class = ProjectSerializer
    permission_classes = [IsAuthenticated,IsManagerOrAdmin ]

    def get_queryset(self):
        user = self.request.user
        if user.is_admin():
            return Project.objects.all()
        if user.is_manager():
            return Project.objects.filter(created_by=user)
        return Project.objects.none()

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)


class ProjectDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = ProjectSerializer
    permission_classes = [IsAuthenticated, ProjectPermission]

    def get_queryset(self):
        user = self.request.user
        if user.is_admin():
            return Project.objects.all()
        if user.is_manager():
            return Project.objects.filter(created_by=user)
        return Project.objects.none()