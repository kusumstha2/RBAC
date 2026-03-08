from django.contrib import admin
from .models import Project

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'created_by', 'created_at', 'updated_at')
    list_filter = ('created_at',)
    search_fields = ('title', 'created_by__email')
    ordering = ('-created_at',)