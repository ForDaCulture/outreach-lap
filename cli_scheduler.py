import os
from apscheduler.schedulers.background import BackgroundScheduler
from datetime import datetime
import atexit
from main import run_batch

# Simple CLI scheduler: schedule a run in X minutes
def schedule_run_in(minutes, city, category, max_leads, approval_mode, sender_name, sender_email):
    scheduler = BackgroundScheduler()
    run_id = 'run-' + datetime.utcnow().strftime('%Y%m%d%H%M%S')
    scheduler.add_job(run_batch, 'date', run_date=datetime.utcnow() + timedelta(minutes=minutes),
                      args=[city, category, max_leads, approval_mode, sender_name, sender_email])
    scheduler.start()
    atexit.register(lambda: scheduler.shutdown())
    print(f"Scheduled run {run_id} in {minutes} minutes.")

if __name__ == '__main__':
    import argparse
    from datetime import timedelta
    parser = argparse.ArgumentParser()
    parser.add_argument('--in-minutes', type=int, required=True)
    parser.add_argument('--city', required=True)
    parser.add_argument('--category', required=True)
    parser.add_argument('--max', type=int, default=8)
    parser.add_argument('--no-approval', action='store_true')
    parser.add_argument('--sender-name', default=os.getenv('SMTP_USER','Your Name'))
    parser.add_argument('--sender-email', default=os.getenv('SMTP_USER','you@example.com'))
    args = parser.parse_args()
    schedule_run_in(args.in_minutes, args.city, args.category, args.max, approval_mode=not args.no_approval, sender_name=args.sender_name, sender_email=args.sender_email)
