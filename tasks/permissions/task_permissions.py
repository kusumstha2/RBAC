from rest_framework.permissions import BasePermission, SAFE_METHODS

class TaskPermission(BasePermission):
    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return request.user.is_authenticated
        return request.user.is_admin() or request.user.is_manager()

    def has_object_permission(self, request, view, obj):
        if request.user.is_admin():
            return True
        if request.user.is_manager():
            return obj.project.created_by == request.user
        if request.user.is_employee() and request.method in ['PATCH']:
            return obj.assigned_to == request.user
        return False