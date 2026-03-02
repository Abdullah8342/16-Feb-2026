'''
    Claim Models.py
'''
from django.db import models
from django.contrib.auth import get_user_model
from Organizations.models import PracticeProcedures
# Create your models here.
User = get_user_model()



class Claim(models.Model):
    '''
        Claim
    '''
    PENDING = "PENDING"
    APPROVE = "APPROVE"
    CANCEL = "CANCEL"
    COMPLETE = "COMPLETE"

    CLAIM_CHOICES = [("C",COMPLETE),("P",PENDING),("A",APPROVE),("CA",CANCEL)]
    patient = models.ForeignKey(User,on_delete=models.CASCADE,related_name='claims')
    procedure = models.ManyToManyField(PracticeProcedures,related_name='claim')
    claim_status = models.CharField(choices=CLAIM_CHOICES,default='P')


    def __str__(self):
        return f"{self.patient.get_full_name} - {self.procedure}"



class Payment(models.Model):
    '''
        Payment
    '''
    COMPLETE = "COMPLETE"
    PENDING = "PENDING"
    PAYMENT_CHOICES = [("C",COMPLETE),("P",PENDING)]
    patient = models.ForeignKey(User,on_delete=models.CASCADE,related_name='payments')
    claim = models.OneToOneField(Claim,on_delete=models.CASCADE,related_name='payments')
    payment_status = models.CharField(choices=PAYMENT_CHOICES,default='C')
    total_payment = models.DecimalField(max_digits=8,decimal_places=2,default="00.00")

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.patient.get_full_name} - {self.payment_status}"
