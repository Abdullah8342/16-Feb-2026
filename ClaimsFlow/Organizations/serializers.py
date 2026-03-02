"""
Organizations Serializers
"""

from django.contrib.auth import get_user_model
from rest_framework import serializers
from .models import Organization, Practice, PracticeProcedures,Procedure

User = get_user_model()


class OrganizationSerializers(serializers.ModelSerializer):
    """
    Organization Serializers
    """

    organization_admin = serializers.PrimaryKeyRelatedField(
        write_only=True, queryset=User.objects.all()
    )
    admin_name = serializers.CharField(
        source="organization_admin.get_full_name", read_only=True
    )

    class Meta:
        """
        Meta
        """

        model = Organization
        fields = [
            "id",
            "name",
            "admin_name",
            "organization_type",
            "organization_admin",
            "organization_email",
            "created_at",
            "updated_at",
        ]


class PracticeSerializers(serializers.ModelSerializer):
    """
    Practice Serializers
    """

    organization = serializers.PrimaryKeyRelatedField(
        write_only=True, queryset=Organization.objects.all()
    )
    organization_name = serializers.CharField(
        source="organization.name", read_only=True
    )

    class Meta:
        """
        Meta
        """

        model = Practice
        fields = [
            "id",
            "practice_name",
            "organization",
            "organization_name",
            "procedure",
            "practice_email",
            "phone",
            "created_at",
        ]


class ProcedureSerializer(serializers.ModelSerializer):
    """
    Procedure Serializer
    """

    class Meta:
        """
        Meta
        """

        model = Procedure
        fields = ["id", "title"]


class PracticeProceduresSerializers(serializers.ModelSerializer):
    """
    Practice Procedures Serializers
    """

    practice = PracticeSerializers(read_only=True)
    practice_id = serializers.PrimaryKeyRelatedField(
        write_only=True, queryset=Practice.objects.all(), source="practice"
    )
    procedure = ProcedureSerializer(read_only=True)
    procedure_id = serializers.PrimaryKeyRelatedField(
        write_only=True, queryset=Procedure.objects.all(), source="procedure"
    )

    class Meta:
        """
        Meta
        """

        model = PracticeProcedures
        fields = ["id", "practice", "practice_id", "procedure","procedure_id", "price"]
