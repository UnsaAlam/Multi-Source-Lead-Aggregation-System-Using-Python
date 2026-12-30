from apscheduler.schedulers.background import BackgroundScheduler
from app.simulator.lead_generator import send_sample_lead
from app.config import settings

scheduler = BackgroundScheduler()

def start_scheduler(base_url: str):
    scheduler.add_job(
        send_sample_lead,
        "interval",
        minutes=settings.SCHEDULER_INTERVAL_MINUTES,
        args=[base_url, settings.SECRET_TOKEN],
        id="sample_lead_job",
        replace_existing=True,
    )
    scheduler.start()

def stop_scheduler():
    if scheduler.running:
        scheduler.shutdown()