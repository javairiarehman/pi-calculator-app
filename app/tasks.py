from app import make_celery, create_app
from app.utils import calculate_pi
import time

app = create_app()
celery = make_celery(app)

@celery.task(bind=True)
def calculate_pi_task(self, n):
    """Calculate Pi with progress updates."""
    n = int(n)
    result = ""
    for i in range(1, n + 1):
        # Fake progress delay
        time.sleep(0.02)
        progress = i / n
        self.update_state(state='PROGRESS', meta={'progress': progress})
    result = calculate_pi(n)
    return {'progress': 1.0, 'result': result}
