from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Payment,Claim

@receiver(post_save,sender=Claim)
def payment(sender,instance,created,**kwargs):
    print(instance)
    if created and instance.status == "Complete":
        Payment.objects.create(claim_id = instance.claim_id,payment_status = True)
