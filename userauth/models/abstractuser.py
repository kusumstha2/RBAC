from django.contrib.auth.models import AbstractUser
from django.db import models
from django.core.validators import RegexValidator
from common.enums.role_enums import UserRole 
from .usermanager import UserManager


class User(AbstractUser):
    username = None
    email = models.EmailField(unique=True)
    role = models.CharField(max_length=20, choices=UserRole.choices)
    
    phone_regex = RegexValidator(
        regex=r'^\d{10,15}$',
        message="Enter a valid phone number (10–15 digits)."
    )
    phone_number = models.CharField(
        max_length=15,
        validators=[phone_regex],
        blank=True,
        null=True
    )

    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []

    objects = UserManager()

    def __str__(self):
        return self.email
    


    # Role check ing methods
    def is_admin(self):
        return self.role == UserRole.ADMIN

    def is_manager(self):
        return self.role == UserRole.MANAGER

    def is_employee(self):
        return self.role == UserRole.EMPLOYEE


