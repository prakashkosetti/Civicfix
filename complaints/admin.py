from django.contrib import admin
from .models import Category, Complaint, Update
admin.site.register([Category, Complaint, Update])
