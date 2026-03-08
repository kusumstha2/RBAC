from rest_framework import permissions

class DailyLogPermission(permissions.BasePermission):
    """
    Object-level permission:
    - Admin can view all
    - Manager can view logs of employees in their projects
    - Employee can view only their own logs
    """

    def has_object_permission(self, request, view, obj):
        user = request.user
        if user.is_admin():
            return True
        elif user.is_manager():
            # Manager can see logs if the task belongs to their projects
            if obj.task and obj.task.project.created_by_id == user.id:
                return True
            return False
        else:  # Employee
            return obj.user_id == user.id