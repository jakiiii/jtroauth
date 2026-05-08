from django.contrib.auth import authenticate


def authenticate_by_email(request, email: str, password: str):
    return authenticate(request=request, username=(email or "").strip().lower(), password=password)
