from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.exceptions import PermissionDenied
from rest_framework import status
from ..serializer import ProjectSerializer
from common.enums.role_enums import UserRole
from common.selectors import get_projects_for_user
from common.permissions.role_based import IsManagerUser

class ProjectDetailView(APIView):
    permission_classes = [IsAuthenticated,IsManagerUser]

    def get(self, request, pk):
        project = get_projects_for_user(request.user, pk)
        serializer = ProjectSerializer(project)
        return Response(serializer.data)

    def patch(self, request, pk):
        project = get_projects_for_user(request.user, pk)
        serializer = ProjectSerializer(project, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    def delete(self, request, pk):
        if request.user.role != UserRole.ADMIN:
            raise PermissionDenied("Only admins can delete projects.")

        project = get_projects_for_user(request.user, pk)
        project.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)