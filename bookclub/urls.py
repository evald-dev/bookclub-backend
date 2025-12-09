from rest_framework import routers
from django.contrib import admin
from django.urls import path, include  # 'include' muss importiert werden
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from clubs.views import ClubViewSet
from users.views import UserViewSet, RegisterView

routers = routers.DefaultRouter()
routers.register('users', UserViewSet)
routers.register('clubs', ClubViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include(routers.urls)),  # Hier werden die API-Routen eingebunden
path('register/', RegisterView.as_view(), name='register'),
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]