import os


os.environ.setdefault("DJANGO_SETTINGS_MODULE", "core.settings.dev")

try:  # pragma: no cover - optional integration
    from celery import Celery
except Exception:  # pragma: no cover
    Celery = None

if Celery is not None:  # pragma: no cover
    app = Celery("jtroauth")
    app.config_from_object("django.conf:settings", namespace="CELERY")
    app.autodiscover_tasks()
