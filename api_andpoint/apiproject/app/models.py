from django.db import models

# Create your models here.
class UserProfile(models.Model):
    name  =models.CharField(max_length=100)
    email =models.EmailField(max_length=200)
    age = models.IntegerField()

    def __str__(self):
        return self.name
