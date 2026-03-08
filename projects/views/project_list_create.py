from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.exceptions import PermissionDenied
from rest_framework import status
from ..serializer import ProjectSerializer
from common.selectors import get_projects_for_user
from common.enums.role_enums import UserRole
from common.permissions.role_based import IsManagerOrAdmin

class ProjectListCreateView(APIView):
    permission_classes = [IsAuthenticated,IsManagerOrAdmin]

    def get(self, request):
        projects = get_projects_for_user(request.user)
        serializer = ProjectSerializer(projects, many=True)
        return Response(serializer.data)

    def post(self, request):
        if request.user.role != UserRole.MANAGER:
            raise PermissionDenied("Only managers can create projects.")

        serializer = ProjectSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(created_by=request.user)
        return Response(serializer.data, status=status.HTTP_201_CREATED)

