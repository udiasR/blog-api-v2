import os

from celery import Celery

from settings.conf import ENV_ID

os.environ.setdefault("DJANGO_SETTINGS_MODULE", f"settings.conf.{ENV_ID}")

app = Celery("blog")
app.config_from_object("django.conf:settings", namespace=Celery)
app.autodiscover_tasks()