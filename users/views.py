
from rest_framework import viewsets, permissions, generics
from rest_framework.permissions import AllowAny

from users.models import User
from users.serializeres import UserSerializer, RegisterSerializer


# Create your views here.
class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all().order_by('-date_joined')
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]

class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    permission_classes = (AllowAny,)  # Jeder darf zugreifen
    serializer_class = RegisterSerializer
