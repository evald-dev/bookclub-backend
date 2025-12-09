from django.db import models

# Create your models here.
class Club(models.Model):
    name = models.CharField(max_length=100)
    users = models.ManyToManyField('users.User', related_name='clubs', blank=True)
    def __str__(self):
        return self.name