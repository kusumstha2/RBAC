# dashboard/views.py
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from common.enums import UserRole
from common.selectors import get_admin_dashboard, get_manager_dashboard, get_employee_dashboard

class DashboardView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user
        if user.role == UserRole.ADMIN:
            data = get_admin_dashboard()
        elif user.role == UserRole.MANAGER:
            data = get_manager_dashboard(user)
        else: 
            data = get_employee_dashboard(user)
        return Response(data)