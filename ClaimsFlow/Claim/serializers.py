"""
Claim Serializer
"""

from rest_framework import serializers
from .models import Claim, Payment
from django.contrib.auth import get_user_model

User = get_user_model()


class ClaimSerializer(serializers.ModelSerializer):
    """
    Claim Serializer
    """

    patient = serializers.PrimaryKeyRelatedField(
        write_only=True, queryset=User.objects.all()
    )
    patient_name = serializers.CharField(read_only=True, source="patient.name")

    class Meta:
        """
        Meta
        """

        model = Claim
        fields = ["id", "patient", "patient_name", "procedure", "claim_status"]

    def create(self, validated_data):
        user = self.context["request"].user
        validated_data["patient"] = user
        return super().create(validated_data)



class PaymentSerializer(serializers.ModelSerializer):
    """
    Payment Serializer
    """

    patient = serializers.PrimaryKeyRelatedField(
        write_only=True, queryset=User.objects.all()
    )
    patient_name = serializers.CharField(read_only=True, source="patient.name")

    class Meta:
        """
        Meta
        """

        model = Payment
        fields = ["id", "patient", "patient_name","claim", "payment_status"]

    def create(self, validated_data):
        user = self.context["request"].user
        validated_data["patient"] = user
        return super().create(validated_data)
