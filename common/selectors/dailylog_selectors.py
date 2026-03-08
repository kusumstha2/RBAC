from dailylog.models import DailyLog

def get_daily_logs_for_user(user):
    qs = DailyLog.objects.select_related("user", "task", "task__project")
    if user.is_admin():
        return qs
    elif user.is_manager():
        # logs of tasks in manager's projects
        return qs.filter(task__project__created_by=user)
    else:  # Employee
        return qs.filter(user=user)