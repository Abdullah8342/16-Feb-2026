from rest_framework import serializers
from .models import Organization, Practice, Patient, Claim, Procedures,Payment
from django.contrib.auth import get_user_model
from .models import Organization

User = get_user_model()


class OrganizationSerializers(serializers.ModelSerializer):
    user = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all(), default=serializers.CurrentUserDefault()
    )

    class Meta:
        model = Organization
        fields = ["id", "user", "name", "location"]
        read_only_fields = ["id"]



class PracticeSerializers(serializers.ModelSerializer):
    organization_id = serializers.PrimaryKeyRelatedField(queryset = Organization.objects.all())
    class Meta:
        model = Practice
        fields = ['id','organization_id','name','location']
        read_only_fields = ['id']


class PatientSerializers(serializers.ModelSerializer):
    practice = PracticeSerializers(read_only = True,many = True,source = 'practice_id')
    practice_id = serializers.PrimaryKeyRelatedField(queryset = Practice.objects.all(),write_only = True,many = True)
    class Meta:
        model = Patient
        fields = ['id','name','practice_id','practice','email','phone']
        read_only_fields = ['id','practice']



class ClaimSerializers(serializers.ModelSerializer):
    patient_id = serializers.PrimaryKeyRelatedField(write_only= True,queryset = Patient.objects.all())
    patient = PatientSerializers(read_only = True,source = 'patient_id')
    class Meta:
        model = Claim
        fields = ['id','patient_id','patient','status']


class PaymentSerializers(serializers.ModelSerializer):
    claim = ClaimSerializers(source = 'claim_id',read_only = True)
    claim_id = serializers.PrimaryKeyRelatedField(write_only = True,queryset = Claim.objects.all())
    class Meta:
        model = Payment
        fields = ['id','claim_id','claim','payment_type','payment_status']


class ProceduresSerializers(serializers.ModelSerializer):
    claim_id = serializers.PrimaryKeyRelatedField(queryset = Claim.objects.all(),write_only = True,many = True)
    claim = ClaimSerializers(read_only = True,source = 'claim_id',many = True)
    class Meta:
        model = Procedures
        fields = ['id','services','claim_id','claim']
