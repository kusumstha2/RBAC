from datetime import date
from rest_framework.exceptions import ValidationError

def validate_due_date(value):
    if value and value < date.today():
        raise ValidationError("Due date cannot be in the past.")
    return value

def validate_status(instance, value):
    if instance and getattr(instance, 'status', None) == 'DONE' and value == 'TODO':
        raise ValidationError("Cannot change a completed task back to TODO.")
    return value

def manager_can_update_task(user, task):
    if user.role == 'Manager' and task.project.created_by != user:
        raise ValidationError("Managers cannot update tasks outside their projects.")