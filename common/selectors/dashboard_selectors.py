
from django.apps import apps


def get_admin_dashboard():
    User = apps.get_model("userauth", "User")  
    Project = apps.get_model("projects", "Project")
    Task = apps.get_model("tasks", "Task")
    return {
        "total_users": User.objects.count(),
        "total_projects": Project.objects.count(),
        "total_tasks": Task.objects.count()
    }

def get_manager_dashboard(manager):
    Project = apps.get_model("projects", "Project")
    Task = apps.get_model("tasks", "Task")
    projects = Project.objects.filter(created_by=manager)
    tasks = Task.objects.filter(project__in=projects)
    return {
        "total_projects": projects.count(),
        "total_tasks": tasks.count(),
        "completed_tasks": tasks.filter(status="DONE").count()
    }

def get_employee_dashboard(employee):
    Task = apps.get_model("tasks", "Task")
    tasks = Task.objects.filter(assigned_to=employee)
    return {
        "total_tasks": tasks.count(),
        "completed_tasks": tasks.filter(status="DONE").count()
    }