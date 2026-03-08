from django.contrib import admin
from tasks.models import Task

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "project", "assigned_to", "status", "due_date", "created_at", "updated_at")
    list_filter = ("status", "project")
    search_fields = ("title", "assigned_to__email", "project__name")
    ordering = ("-created_at",)