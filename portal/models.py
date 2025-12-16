from django.db import models
from django.contrib.auth.models import User

class University(models.Model):
    name = models.CharField(max_length=200)
    location = models.CharField(max_length=200)
    website = models.URLField(blank=True)

    def __str__(self):
        return self.name

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    university = models.ForeignKey(University, on_delete=models.SET_NULL, null=True, blank=True)
    bio = models.TextField(blank=True)
    is_verified_student = models.BooleanField(default=False)

    def __str__(self):
        return self.user.username

class Opportunity(models.Model):
    TYPE_CHOICES = [
        ('HACKATHON', 'Hackathon'),
        ('EVENT', 'Event'),
        ('INTERNSHIP', 'Internship'),
        ('WORKSHOP', 'Workshop'),
        ('OTHER', 'Other'),
    ]

    title = models.CharField(max_length=200)
    description = models.TextField()
    type = models.CharField(max_length=20, choices=TYPE_CHOICES)
    link = models.URLField()
    date = models.DateTimeField()
    posted_by = models.ForeignKey(User, on_delete=models.CASCADE)
    university = models.ForeignKey(University, on_delete=models.SET_NULL, null=True, blank=True) # Optional: if event is uni-specific
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
