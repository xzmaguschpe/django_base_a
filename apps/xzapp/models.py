from django.db import models
from django.contrib.auth.models import User


class Info(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    text = models.TextField()

    created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.text