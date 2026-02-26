"""
Organizations Model
"""

from django.db import models
from django.conf import settings

User = settings.AUTH_USER_MODEL


# Create your models here.
class Organization(models.Model):
    """
    Organization Model
    """

    NON_PROFITS = "NON PROFITS"
    CORPORATIONS = "CORPORATIONS"
    NGO = "NON GOVERNMENTAL ORGANIZATIONS"
    GOVERNMENTAL_AGENCIES = "GOVERNMENTAL AGENCIES"
    ORGANIZATIONS_CHOICES = [
        ("NP", NON_PROFITS),
        ("COR", CORPORATIONS),
        ("NGO", NGO),
        ("GA", GOVERNMENTAL_AGENCIES),
    ]
    organization_type = models.CharField(
        choices=ORGANIZATIONS_CHOICES, default="COR", max_length=3
    )
    name = models.CharField(max_length=250)
    organization_admin = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, related_name="organizations"
    )
    organization_email = models.EmailField(blank=True)


    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} - {self.organization_admin.get_full_name}"


class Practice(models.Model):
    """
    Organization Practice
    """

    organization = models.ForeignKey(
        Organization, on_delete=models.CASCADE, related_name="practices"
    )
    practice_name = models.CharField(max_length=250)
    practice_email = models.EmailField(blank=True)
    phone = models.CharField(max_length=11,blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.practice_name} - {self.organization.name}"


# TODO: Add Meta Class In Models For organization and practice_name Unique To Gather
