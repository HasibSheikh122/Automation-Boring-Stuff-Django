from django.contrib import admin
from .models import Student, Kaggle, Customer

# Register your models here.
admin.site.register(Student)
admin.site.register(Kaggle)
admin.site.register(Customer)