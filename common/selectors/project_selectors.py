# projects/selectors.py
from django.shortcuts import get_object_or_404
from projects.models import Project
from common.enums.role_enums import UserRole

def get_projects_for_user(user, pk=None):
    """
    Returns projects accessible to the user.
    - If pk is provided, returns a single project (or 404 if not accessible).
    - If pk is None, returns a queryset of all accessible projects.
    """
    base_qs = Project.objects.select_related("created_by")

    if user.role == UserRole.ADMIN:
        queryset = base_qs
    elif user.role == UserRole.MANAGER:
        queryset = base_qs.filter(created_by=user)
    else:
        queryset = base_qs.none()

    if pk:
        # Optimized single object retrieval
        return get_object_or_404(queryset, pk=pk)

    return queryset