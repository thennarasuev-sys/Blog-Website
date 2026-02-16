from django.core.management.base import BaseCommand
from debugapp.models import Category
from typing import Any

class Command(BaseCommand):
    help = " This Command inserts category datas"

    def handle(self, *args: Any, **options: Any):
        #Delete exist data

        Category.objects.all().delete()
        
        categories = ["sports","technology","science","Arts","Food"]

        for catgeory in categories:

            Category.objects.create(name = catgeory)

        self.stdout.write(self.style.SUCCESS("Completed inserting data"))