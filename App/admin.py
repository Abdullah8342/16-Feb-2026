from django.contrib import admin
from .models import Organization,Practice,Patient,Claim,Procedures
# Register your models here.
admin.site.register(Organization)
admin.site.register(Practice)
admin.site.register(Patient)
admin.site.register(Claim)
admin.site.register(Procedures)
