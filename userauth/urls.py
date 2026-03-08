from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView
from .views.token_obtain_view import MyTokenObtainPairView  # custom view
from .views.usercreate_views import UserCreateAPIView  # admin create user

urlpatterns = [
    path("createuser/", UserCreateAPIView.as_view(), name="user-register"),
    path("login/", MyTokenObtainPairView.as_view(), name="login"),
    path("refresh/", TokenRefreshView.as_view(), name="token_refresh"),
]