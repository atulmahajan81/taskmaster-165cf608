from celery import Celery

celery_app = Celery('tasks', broker='redis://localhost:6379/0')

@celery_app.task
def send_email(email_address: str, subject: str, body: str):
    # Send email logic
    pass