"""
Organizations Model
"""

from django.db import models
from django.conf import settings

User = settings.AUTH_USER_MODEL


# Create your models here.

class Procedure(models.Model):
    '''
        Procedure
    '''
    title = models.CharField(unique=True)

    def __str__(self):
        return f"{self.title}"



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
    phone = models.CharField(max_length=11, blank=True)
    procedure = models.ManyToManyField(
        Procedure, related_name="practice", through="PracticeProcedures"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.practice_name} - {self.organization.name}"

    class Meta:
        """
        One User Can't Take Duplicate Practice_name
        """

        unique_together = ["organization", "practice_name"]






class PracticeProcedures(models.Model):
    """
    Additional Fields In PracticeProcedures
    """

    practice = models.ForeignKey(
        Practice, on_delete=models.CASCADE, related_name="practice_procedures"
    )
    procedure = models.ForeignKey(
        Procedure, on_delete=models.CASCADE, related_name="practice_procedures"
    )
    price = models.DecimalField(decimal_places=2, max_digits=8, default="1200.00")

    class Meta:
        """
        Can't Duplicate Practice And Procedure
        """

        unique_together = ["practice", "procedure"]
