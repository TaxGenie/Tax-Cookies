from celery import Celery
import os
from dotenv import load_dotenv

load_dotenv()

RABBIT_URL = os.getenv("CELERY_BROKER_URL", "pyamqp://guest@localhost//")  # RabbitMQ
RESULT_BACKEND = os.getenv("CELERY_RESULT_BACKEND", "redis://localhost:6379/0")

celery_app = Celery("app", broker=RABBIT_URL, backend=RESULT_BACKEND)
celery_app.conf.task_routes = {"app.tasks.*": {"queue": "default"}}
