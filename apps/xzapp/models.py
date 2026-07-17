from django.db import models


class Info(models.Model):

    text = models.TextField()

    created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.text