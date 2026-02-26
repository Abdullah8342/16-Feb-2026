"""
Organizations Serializers
"""

from django.contrib.auth import get_user_model
from rest_framework import serializers
from .models import Organization, Practice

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
    organization = serializers.PrimaryKeyRelatedField(write_only = True,queryset = Organization.objects.all())
    organization_name = serializers.CharField(source = 'organization.name',read_only = True)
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
            "practice_email",
            "phone",
            "created_at",
        ]
