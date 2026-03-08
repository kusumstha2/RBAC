# common/permissions/object_level.py
from rest_framework.permissions import BasePermission
from common.enums.role_enums import UserRole

class TaskPermission(BasePermission):
    """
    - Admin: can update any task
    - Manager: can update tasks in their projects
    - Employee: can update tasks assigned to them
    """

    def has_permission(self, request, view):
        # Any authenticated user can list/get their tasks
        return request.user.is_authenticated

    def has_object_permission(self, request, view, obj):
        if request.user.role == UserRole.ADMIN:
            return True
        if request.user.role == UserRole.MANAGER:
            return obj.project.created_by == request.user
        if request.user.role == UserRole.EMPLOYEE:
            return obj.assigned_to == request.user
        return False