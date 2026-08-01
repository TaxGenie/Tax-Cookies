from .celery_app import celery_app
from time import sleep

@celery_app.task(bind=True)
def send_email_task(self, to_email: str, subject: str, body: str):
    # placeholder: integrate with SMTP or an email API
    sleep(1)
    return {"status": "sent", "to": to_email}
