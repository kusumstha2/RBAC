from django.core.mail import send_mail

def send_welcome_email(user):
    send_mail(
        "Welcome to TeamFlow Lite",
        f"Hello {user.email}, your account has been created.",
        "no-reply@teamflow.com",
        [user.email],
    )