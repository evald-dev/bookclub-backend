from django.shortcuts import render
from rest_framework import viewsets, permissions

from clubs.models import Club
from clubs.serializers import ClubSerializer


# Create your views here.
class ClubViewSet(viewsets.ModelViewSet):
    queryset = Club.objects.all()
    serializer_class = ClubSerializer
    permission_classes = [permissions.IsAuthenticated]