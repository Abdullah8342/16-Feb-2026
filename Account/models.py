from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.
class CustomUser(AbstractUser):
    ROLL_CHOICES = [("OA","Organization Admin"),("PU","Practice User")]
    roll = models.CharField(choices=ROLL_CHOICES,default='Practice User')
