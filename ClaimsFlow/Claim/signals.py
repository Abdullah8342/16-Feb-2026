from django.shortcuts import get_object_or_404
from django.dispatch import receiver
from django.db.models.signals import post_save
from .models import Payment,Claim

@receiver(post_save,sender=Payment)
def update_claim_status(sender,instance,created,**kwargs):
    '''
        Update Claim Status When Payment Is Created
    '''
    if created:
        print(instance.id)
        claim_object = get_object_or_404(Claim,payments = instance.id)
        claim_object.claim_status = 'C'
        claim_object.save()
