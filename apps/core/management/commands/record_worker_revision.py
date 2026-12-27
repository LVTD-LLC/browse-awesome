from django.core.management.base import BaseCommand

from apps.core.worker_revisions import record_worker_revision


class Command(BaseCommand):
    help = "Record which revision this worker container runs, for the deploy check."

    def handle(self, *args, **options):
        record_worker_revision()
