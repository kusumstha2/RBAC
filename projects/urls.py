from django.urls import path
from .views import ProjectListCreateView, ProjectDetailView

app_name = "projects"

urlpatterns = [
    path('projects/', ProjectListCreateView.as_view(), name='project-list-create'),
    path('projects/<int:pk>/', ProjectDetailView.as_view(), name='project-detail'),
]