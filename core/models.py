from django.db import models

# Create your models here.
class Course(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    duration = models.IntegerField(help_text="Duration in hours")

class Trainer(models.Model):
    name = models.CharField(max_length=100)
    bio = models.TextField()
    experience_years = models.PositiveIntegerField()

class Announcement(models.Model):
    title = models.CharField(max_length=100)
    message = models.TextField()
    date_posted = models.DateField(auto_now_add=True)

