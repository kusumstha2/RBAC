from django.urls import path
from .views import DailyLogListCreateView, DailyLogDetailView

urlpatterns = [
    path('daily-logs/', DailyLogListCreateView.as_view(), name='dailylog-list-create'),
    path('daily-logs/<int:pk>/', DailyLogDetailView.as_view(), name='dailylog-detail'),
]