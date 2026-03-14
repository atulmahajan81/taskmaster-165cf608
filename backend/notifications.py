from celery import Celery
import os

BROKER_URL = os.getenv('BROKER_URL', 'redis://localhost:6379/0')
celery_app = Celery('notifications', broker=BROKER_URL)

@celery_app.task
def send_email(email_data):
    # Send email logic