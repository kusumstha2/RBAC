from django.contrib import admin
from .models import DailyLog

@admin.register(DailyLog)
class DailyLogAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'task', 'start_time', 'end_time', 'hours_spent', 'created_at')
    list_filter = ('user', 'task__project', 'created_at')
    search_fields = ('user__email', 'task__title', 'description')
    readonly_fields = ('hours_spent', 'created_at')