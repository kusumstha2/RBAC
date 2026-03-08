from rest_framework.permissions import BasePermission

class DailyLogPermission(BasePermission):
    """
    Admin: full access
    Manager: can view logs for tasks in their projects
    Employee: only own logs
    """
    def has_permission(self, request, view):
        return request.user.is_authenticated

    def has_object_permission(self, request, view, obj):
        user = request.user
        if user.is_admin():
            return True
        if user.is_manager():
            return obj.task.project.created_by == user
        if user.is_employee():
            return obj.user == user
        return False