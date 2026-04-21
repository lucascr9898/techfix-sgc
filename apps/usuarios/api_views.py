from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework import serializers


class CustomTokenSerializer(TokenObtainPairSerializer):
    def validate(self, attrs):
        data = super().validate(attrs)
        data['username'] = self.user.username
        data['perfil'] = self.user.perfil
        data['nome'] = self.user.get_full_name() or self.user.username
        return data


class LoginAPIView(TokenObtainPairView):
    serializer_class = CustomTokenSerializer
