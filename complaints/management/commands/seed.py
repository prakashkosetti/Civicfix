from django.core.management.base import BaseCommand
from complaints.models import Category
class Command(BaseCommand):
    def handle(self, *args, **kwargs):
        for n in ["Pothole","Garbage","Streetlight","Water leak","Drainage"]:
            Category.objects.get_or_create(name=n)
        self.stdout.write("Categories added")
