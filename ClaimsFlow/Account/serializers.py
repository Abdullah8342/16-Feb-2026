"""
Account Serializers
"""

from rest_framework import serializers
from .models import User


class UserSerializer(serializers.ModelSerializer):
    """
    User Serializer
    """

    password = serializers.CharField(write_only=True, required=True)
    conform_password = serializers.CharField(write_only=True, required=True)

    class Meta:
        """
        Meta Class
        """

        model = User
        fields = [
            "id",
            "username",
            "first_name",
            "last_name",
            "email",
            "roll",
            "password",
            "conform_password",
        ]

    def validate(self, attrs):
        if attrs["password"] != attrs["conform_password"]:
            raise serializers.ValidationError("Conform Password Does Not Match")
        return super().validate(attrs)

    def create(self, validated_data):
        validated_data.pop('conform_password')
        password = validated_data.pop('password')
        user = User.objects.create_user(**validated_data)
        user.set_password(password)
        user.save()
        return user
