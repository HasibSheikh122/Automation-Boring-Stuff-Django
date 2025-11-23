from django.core.management.base import BaseCommand
from dataentry.models import Kaggle
import csv


class Command(BaseCommand):
    help = "Import data from CSV File"

    def add_arguments(self, parser):
        parser.add_argument('file_path', type=str, help='Path to the CSV file')

    def handle(self, *args, **kwargs):
        file_path = kwargs['file_path']
        with open(file_path, 'r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                Kaggle.objects.create(**row)
        self.stdout.write(self.style.SUCCESS('Data imported from CSV successfully!'))