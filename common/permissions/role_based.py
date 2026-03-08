from rest_framework.permissions import BasePermission
from common.enums import UserRole

class IsAdminUser(BasePermission):
    """Allow access only to Admins"""
    def has_permission(self, request, view):
        return request.user.role == UserRole.ADMIN

class IsManagerUser(BasePermission):
    """Allow access only to Managers"""
    def has_permission(self, request, view):
        return request.user.role == UserRole.MANAGER

class IsEmployeeUser(BasePermission):
    """Allow access only to Employees"""
    def has_permission(self, request, view):
        return request.user.role == UserRole.EMPLOYEE

class IsManagerOrAdmin(BasePermission):
    """Allow access to Manager or Admin"""
    def has_permission(self, request, view):
        return request.user.role in [UserRole.MANAGER, UserRole.ADMIN]