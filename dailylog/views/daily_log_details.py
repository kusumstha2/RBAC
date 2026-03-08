from rest_framework import generics, permissions
from dailylog.serializers import DailyLogSerializer
from dailylog.models import DailyLog
from common.selectors.dailylog_selectors import get_daily_logs_for_user
from common.permissions import DailyLogPermission   

# List and create daily logs


# Retrieve, update, delete a single daily log
class DailyLogDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = DailyLogSerializer
    queryset = DailyLog.objects.select_related("user", "task", "task__project")
    permission_classes = [permissions.IsAuthenticated, DailyLogPermission]

    def get_queryset(self):
        # Extra safety: filter queryset to logs the user can see
        return get_daily_logs_for_user(self.request.user)