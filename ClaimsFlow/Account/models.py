'''
    Account Custom Model
'''
from django.db import models
from django.contrib.auth.models import AbstractUser


# Create your models here.
class User(AbstractUser):
    '''
    Roll Base Authentication
    '''

    ORGANIZATION_ADMIN = "ORGANIZATION ADMIN"
    PATIENT_USER = "PATIENT USER"
    ROLL_CHOICES = [("OA", ORGANIZATION_ADMIN), ("PU", PATIENT_USER)]
    roll = models.CharField(choices=ROLL_CHOICES, default="PU",max_length=2)
