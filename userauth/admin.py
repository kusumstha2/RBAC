

from django.contrib import admin
from .models.abstractuser import User


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "email",
        "role",
        "phone_number",
        "is_active",
        "is_staff",
        "created_at",
    )

    list_filter = ("role", "is_active", "is_staff")

    search_fields = ("email", "phone_number")

    ordering = ("-created_at",)