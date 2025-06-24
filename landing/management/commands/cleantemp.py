import os
from django.core.management.base import BaseCommand
from django.conf import settings

class Command(BaseCommand):
    help = 'Remove all files from the temp_dir directory in the project root.'

    def handle(self, *args, **options):
        # Get the absolute path to temp_dir in the project root
        temp_dir = os.path.join(settings.BASE_DIR, 'temp_dir')

        if not os.path.exists(temp_dir):
            self.stdout.write(self.style.WARNING(f"Directory does not exist: {temp_dir}"))
            return

        removed = 0
        for filename in os.listdir(temp_dir):
            file_path = os.path.join(temp_dir, filename)
            if os.path.isfile(file_path):
                try:
                    os.remove(file_path)
                    removed += 1
                except Exception as e:
                    self.stdout.write(self.style.ERROR(f"Failed to remove {file_path}: {e}"))
        self.stdout.write(self.style.SUCCESS(f"Removed {removed} files from {temp_dir}"))