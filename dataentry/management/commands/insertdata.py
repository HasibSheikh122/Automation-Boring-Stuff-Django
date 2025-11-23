# I want to add some data to the database using the custom command

from django.core.management.base import BaseCommand
from dataentry.models import Student
class Command(BaseCommand):
    help = "It will insert data to the database"

    def handle(self, *args, **kwargs):
        #logic goes here
        dataset = [
            {'roll_no': 1002, 'name': 'Najib',  'age':21},
            {'roll_no': 1003, 'name': 'Abdulla',  'age':21},
            {'roll_no': 1004, 'name': 'Mehedi',  'age':24},
            {'roll_no': 1005, 'name': 'Araf',  'age':20},
            {'roll_no': 1007, 'name': 'Jabir',  'age':25},
        ]
        
        for data in dataset:
            roll_no = data['roll_no']
            existing_record = Student.objects.filter(roll_no=roll_no).exists()
            if not existing_record:
                Student.objects.create(roll_no=data['roll_no'],name=data['name'], age=data['age'])
            else:
                self.stdout.write(self.style.WARNING(f'Student with roll no {roll_no} already exists'))
            
        #Student.objects.create(roll_no=1001,name='Hasib', age=20)
        self.stdout.write(self.style.SUCCESS('Data inserted successfully!'))
