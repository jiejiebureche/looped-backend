from django.contrib.auth import get_user_model, authenticate
from rest_framework import serializers
from django.utils.translation import gettext_lazy as _  

User = get_user_model()

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['email', 'password', 'username', 'name', 'age']
        extra_kwargs = {'password': {'write_only': True}}
        
    def create(self, validated_data):
        # create user but set inactive until they confirm email
        user = User.objects.create_user(**validated_data)
        user.is_active = False
        user.save()
        return user


class EmailAuthTokenSerializer(serializers.Serializer):
    email = serializers.EmailField(label=_("Email"))
    password = serializers.CharField(
        label=_("Password"),
        style={"input_type": "password"},
        trim_whitespace=False,
    )

    def validate(self, attrs):
        email = attrs.get("email")
        password = attrs.get("password")

        if email and password:
            user = authenticate(
                request=self.context.get("request"),
                username=email,
                password=password
            )
            if not user:
                raise serializers.ValidationError(
                    _("Unable to log in with provided credentials."),
                    code="authorization",
                )
        else:
            raise serializers.ValidationError(
                _("Must include 'email' and 'password'."),
                code="authorization",
            )

        if not user.is_active:
            raise serializers.ValidationError(
                _("Please verify your email before logging in."),
                code="authorization",
            )

        attrs["user"] = user
        return attrs
