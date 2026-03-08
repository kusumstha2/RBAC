# common/selectors/task_selectors.py
from django.shortcuts import get_object_or_404
from tasks.models import Task
from common.enums.role_enums import UserRole

def get_tasks_for_user(user, task_id=None):
    """
    Returns tasks accessible to the user.
    - If task_id is provided, returns a single task (or 404 if not accessible)
    - If task_id is None, returns a queryset of all accessible tasks
    """
    base_qs = Task.objects.select_related('project', 'assigned_to')

    if user.role == UserRole.ADMIN:
        queryset = base_qs
    elif user.role == UserRole.MANAGER:
        queryset = base_qs.filter(project__created_by=user)
    elif user.role == UserRole.EMPLOYEE:
        queryset = base_qs.filter(assigned_to=user)
    else:
        queryset = base_qs.none()

    if task_id:
        return get_object_or_404(queryset, id=task_id)

    return queryset