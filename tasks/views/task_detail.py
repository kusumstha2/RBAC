from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from tasks.serializers import TaskSerializer  
from common.permissions import TaskPermission
from common.selectors.task_selectors import get_tasks_for_user



class TaskDetailView(generics.RetrieveUpdateAPIView):
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated, TaskPermission]

    def get_object(self):
        task = get_tasks_for_user(
            self.request.user,
            task_id=self.kwargs["task_id"]
        )
        self.check_object_permissions(self.request, task)
        return task