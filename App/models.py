from django.db import models
from django.contrib.auth import get_user_model

# Create your models here.
User = get_user_model()


class Organization(models.Model):
    user = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, related_name="organizations"
    )
    name = models.CharField(max_length=150)
    location = models.CharField(max_length=200)

    def __str__(self):
        return f"Organization's Name -: {self.name}"


class Practice(models.Model):
    organization_id = models.ForeignKey(
        Organization, on_delete=models.CASCADE, related_name="practices"
    )
    name = models.CharField(max_length=150)
    location = models.CharField(max_length=200)

    def __str__(self):
        return f"Organization -:{self.organization_id.name} Practice -: {self.name}"


class Patient(models.Model):
    practice_id = models.ManyToManyField(Practice, related_name="patients")
    name = models.CharField(max_length=150)
    phone = models.CharField(max_length=11)
    email = models.EmailField(blank=True)

    def __str__(self):
        return f"Patient Name -:{self.name}"


class Claim(models.Model):
    STATUS_CHOICES = [("Pending", "Pending"), ("Complete", "Complete")]
    patient_id = models.ForeignKey(
        Patient, on_delete=models.CASCADE, related_name="claims"
    )
    status = models.CharField(choices=STATUS_CHOICES, default="Pending")

    def __str__(self):
        return f"{self.patient_id.name}'s Claim"

class Payment(models.Model):
    PAYMENT_CHOICES = [("Insurance","Insurance"),("Self Payed","Self Payed")]
    claim_id = models.OneToOneField(Claim,on_delete=models.CASCADE,related_name='payment')
    payment_type = models.CharField(choices=PAYMENT_CHOICES,default='Self Payed')
    payment_status = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


class Procedures(models.Model):
    services = models.CharField(max_length=150, unique=True)
    claim_id = models.ManyToManyField(Claim, related_name="procedures")

    def __str__(self):
        return f"{self.services}"
