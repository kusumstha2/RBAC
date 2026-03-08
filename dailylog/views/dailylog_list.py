
from rest_framework import generics, permissions
from dailylog.serializers.dailylog_serializers import DailyLogSerializer
from common.permissions import IsManagerOrAdmin 
from common.selectors.dailylog_selectors import get_daily_logs_for_user




class DailyLogListCreateView(generics.ListCreateAPIView):
    serializer_class = DailyLogSerializer
    permission_classes = [permissions.IsAuthenticated]  # Everyone must be logged in

    def get_permissions(self):
        """
        For POST requests, restrict creation to Managers or Admins.
        GET requests allowed for all, filtered by role.
        """
        if self.request.method == "POST":
            return [IsManagerOrAdmin()]
        return super().get_permissions()

    def get_queryset(self):
        # Filter logs based on user role and project ownership
        return get_daily_logs_for_user(self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
