from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from .models import Task
from serializers import TaskSerializer

class TaskView(APIView):
    permission_classes = [IsAuthenticated]

    def get_queryset(self, user):
    
        if user.role == "Admin":
            return Task.objects.all().select_related('project', 'assigned_to')
        if user.role == "Manager":
            return Task.objects.filter(project__created_by=user).select_related('project', 'assigned_to')
        if user.role == "Employee":
            return Task.objects.filter(assigned_to=user).select_related('project', 'assigned_to')
        return Task.objects.none()

    def get(self, request):
        user = request.user
        tasks = self.get_queryset(user)
        serializer = TaskSerializer(tasks, many=True)
        return Response(serializer.data)

    def post(self, request):
        user = request.user
        if user.role != "Manager":
            return Response({"detail": "Only Managers can create tasks"}, status=403)

        serializer = TaskSerializer(data=request.data, context={'request': request})
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    def patch(self, request, task_id):
        try:
            task = Task.objects.select_related('project', 'assigned_to').get(id=task_id)
        except Task.DoesNotExist:
            return Response({"detail": "Task not found"}, status=404)

        user = request.user

       
        if user.role == "Employee" and task.assigned_to != user:
            return Response({"detail": "You cannot update this task"}, status=403)     # yeta pani lekheko xa ani serializer ma pani check 
        if user.role == "Manager" and task.project.created_by != user:
            return Response({"detail": "You cannot update tasks outside your projects"}, status=403)
   

        serializer = TaskSerializer(task, data=request.data, partial=True, context={'request': request})
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)