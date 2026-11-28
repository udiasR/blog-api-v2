from rest_framework.serializers import ModelSerializer

from django.contrib.auth.password_validation import validate_password
from rest_framework.serializers import EmailField, CharField
from django.core.exceptions import ValidationError

from apps.auths.models import CustomUser


class CustomUserBaseSerializer(ModelSerializer):
    class Meta:
        model = CustomUser
        fields = '__all__'


class CustomUserRegisterSerializer(ModelSerializer):
    class Meta:
        model = CustomUser
        fields = ('email', 'first_name', 'last_name', 'password')
        extra_kwargs = {
            "password": {"write_only": True},
        }



    def validate_email(self, value: str):
        """ Validates the email field"""
        email: str = value.lower()

        if CustomUser.objects.filter(email=email).exists():
            return ValidationError("user with such email already exists")
        return email


    def validate_passwords(self, value: str) -> str:
        # try:
        validate_password(value)
        # except
        return value


    def create(self):
        pass


class CustomUserLoginSerializer(ModelSerializer):
    email = EmailField(required=True, max_length=CustomUser.EMAIL_MAX_LEN)
    password = CharField(required=True)


    def validate_email(self, value:str)->str:
        """Validates the email field"""
        return value.lower()

    def validate(self):
        pass


class CustomUserMeSerializer(ModelSerializer):
    class Meta:
        model = CustomUser
        fields = ("first_name", "last_name")
        exclude = ("email",)