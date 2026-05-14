import time

from celery import shared_task

from listings.models import Listing


@shared_task
def update_listings_count() -> str:
    """Periodic task for counting published listings."""
    count = Listing.objects.filter(status="published").count()
    return f"Published listings count: {count}"


@shared_task
def simulate_heavy_operation() -> str:
    """Delayed asynchronous task example."""
    time.sleep(10)
    return "Heavy async operation completed"