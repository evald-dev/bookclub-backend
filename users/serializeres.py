from rest_framework import serializers

from users.models import User


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('url', 'username', 'email', 'clubs')


class RegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('username', 'password', 'email')
        # Wichtig: Das Passwort darf man schreiben, aber es soll nicht
        # in der Antwort (Response) wieder zurückgeschickt werden (Sicherheit!)
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        # create_user kümmert sich automatisch um das Hashing des Passworts
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data.get('email'),
            password=validated_data['password']
        )
        return user