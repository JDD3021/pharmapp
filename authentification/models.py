from django.db import models


class User(models.Model): 

    username = models.CharField(max_length=150)
    email = models.EmailField()

    class Meta:
        verbose_name = "User"
        ordering = ['username']

class Profile(models.Model): 

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    bio = models.TextField(blank=True)

    class Meta:
        verbose_name = "Profile"
        ordering = ['user']
