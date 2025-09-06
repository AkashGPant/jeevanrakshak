from django.db import models
from users.models import User

class Module(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    disaster_type = models.CharField(max_length=50, choices=[
        ('earthquake', 'Earthquake'),
        ('flood', 'Flood'),
        ('fire', 'Fire'),
        ('cyclone', 'Cyclone'),
    ])
    points = models.IntegerField(default=10)

    def __str__(self):
        return self.title

class Progress(models.Model):
    student = models.ForeignKey(User, on_delete=models.CASCADE, limit_choices_to={'role': 'student'})
    module = models.ForeignKey(Module, on_delete=models.CASCADE)
    completed = models.BooleanField(default=False)
    score = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.student.username} - {self.module.title}"
