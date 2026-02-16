from django.core.management.base import BaseCommand
from debugapp.models import Post,Category
from typing import Any
import random

class Command(BaseCommand):
    help = " This Command inserts post datas"

    def handle(self, *args: Any, **options: Any):
        #Delete exist data

        Post.objects.all().delete()
        
        title = [
    "Exploring Django Basics",
    "Django Models Explained",
    "URL Routing in Django",
    "Django Templates Overview",
    "Working with Django Admin",
    "Static Files in Django",
    "Using MySQL with Django",
    "Django Forms Made Easy",
    "Django Authentication",
    "Deploy Django on Render",
    "Django REST Framework Intro",
    "Pagination in Django",
    "Debugging Django Apps",
    "Django Signals",
    "File Upload in Django",
    "Django Middleware Explained",
    "Django Caching System",
    "Django Testing Basics",
    "Django Security Features",
    "Django Performance Tips"
]

        content = [
            "Learn how Django handles models, views, and templates.",
            "A deep dive into Django ORM and database relations.",
            "How to map URLs to views using path() and re_path().",
            "Understanding template inheritance and context.",
            "Customizing the built-in admin interface.",
            "Learn to manage CSS, JS, and images in Django.",
            "How to connect Django to a MySQL database.",
            "Build forms with ModelForm and handle user input.",
            "How to create login, logout, and register pages.",
            "Step-by-step deployment guide for beginners.",
            "Create REST APIs with Django REST Framework.",
            "Display many records in pages using Paginator.",
            "Common errors and how to fix them quickly.",
            "Use signals to trigger actions automatically.",
            "Handle image and file uploads safely.",
            "Learn what middleware is and how to write one.",
            "Speed up your site with caching strategies.",
            "Write and run tests for your Django app.",
            "Best practices for securing your web app.",
            "Optimize queries and improve load times."
        ]

        img_url =["https://picsum.photos/id/1/800/400",
                "https://picsum.photos/id/2/800/400",
                "https://picsum.photos/id/3/800/400",
                "https://picsum.photos/id/4/800/400",
                "https://picsum.photos/id/5/800/400",
                "https://picsum.photos/id/6/800/400",
                "https://picsum.photos/id/7/800/400",
                "https://picsum.photos/id/8/800/400",
                "https://picsum.photos/id/9/800/400",
                "https://picsum.photos/id/10/800/400",
                "https://picsum.photos/id/11/800/400",
                "https://picsum.photos/id/12/800/400",
                "https://picsum.photos/id/13/800/400",
                "https://picsum.photos/id/14/800/400",
                "https://picsum.photos/id/15/800/400",
                "https://picsum.photos/id/16/800/400",
                "https://picsum.photos/id/17/800/400",
                "https://picsum.photos/id/18/800/400",
                "https://picsum.photos/id/19/800/400",
                "https://picsum.photos/id/20/800/400"
                ]
        categories = Category.objects.all()
        for title , content,img_url in zip(title,content,img_url):
            category = random.choice(categories) 
            Post.objects.create(title=title,content=content,img_url=img_url,category = category)

        self.stdout.write(self.style.SUCCESS("Completed inserting data"))