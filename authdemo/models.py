from django.db import models


class DemoUser(models.Model):
    login = models.CharField(max_length=100, unique=True)
    password = models.CharField(max_length=100)  # Clair uniquement pour la démo pédagogique
    role = models.CharField(max_length=20, default="user")

    def __str__(self):
        return f"{self.login} ({self.role})"