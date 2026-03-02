"""
Patient Models.py
"""

from django.db import models
from django.contrib.auth import get_user_model
from Organizations.models import Practice

# Create your models here.
User = get_user_model()


class Patient(models.Model):
    """
    Patient
    """

    MALE = "Male"
    FEMALE = "Female"
    OTHER = "Other"
    NOT_SAY = "Prefer not to say"
    GENDER_CHOICES = [("M", MALE), ("F", FEMALE), ("O", OTHER), ("N", NOT_SAY)]

    user = models.OneToOneField(User,on_delete=models.CASCADE)
    name = models.CharField(max_length=150)
    age = models.IntegerField(null=True)
    gender = models.CharField(choices=GENDER_CHOICES,default="M")
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=11, blank=True)
    practice = models.ManyToManyField(Practice)

    def __str__(self):
        return f"Patient's Name -: {self.name}"
