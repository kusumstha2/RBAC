from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from common.permissions.role_based import IsManagerUser
from common.selectors.task_selectors import get_tasks_for_user
from common.pagination import DefaultPagination
from tasks.serializers.task_serializers import TaskSerializer

class TaskListCreateView(generics.ListCreateAPIView):
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated]
    pagination_class = DefaultPagination

    def get_queryset(self):
        return get_tasks_for_user(self.request.user)

    def get_permissions(self):
        if self.request.method == "POST":
            return [IsAuthenticated(), IsManagerUser()]
        return super().get_permissions()

    def perform_create(self, serializer):
        serializer.save()

