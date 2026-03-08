from rest_framework.permissions import BasePermission, SAFE_METHODS
from common.enums import UserRole

class ProjectPermission(BasePermission):
    """
    Object-level permission for Project:
    - Admin: can do anything
    - Manager: can read/write only their own projects
    """

    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return request.user.is_authenticated
        return request.user.role in [UserRole.ADMIN, UserRole.MANAGER]

    def has_object_permission(self, request, view, obj):
        if request.user.role == UserRole.ADMIN:
            return True
        if request.user.role == UserRole.MANAGER:
            return obj.created_by == request.user
        return False