from django.apps import AppConfig


class ClaimConfig(AppConfig):
    name = 'Claim'
    def ready(self):
        import Claim.signals
