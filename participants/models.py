from django.db import models

class Participant(models.Model):
    PROGRESS_CHOICES = [
        ("completed", "Completed"),
        ("pending", "Pending"),
        ("rejected", "Rejected"),
    ]

    name = models.CharField(max_length=150)
    school = models.CharField(max_length=200)
    gender = models.CharField(max_length=1, choices=[("M", "M"), ("F", "F")])
    age = models.PositiveIntegerField()
    progress = models.CharField(max_length=10, choices=PROGRESS_CHOICES, default="pending")

    def __str__(self):
        return self.name
