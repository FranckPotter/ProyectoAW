"""
URL configuration for agro_wize project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from rest_framework import routers
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import permissions
#from usuario.views import (RolViewSet, UsuarioViewSet)

#from rest_framework import routers
#from usuarios.views import UsuarioViewSet, RolViewSet
#from django.urls import include, path



'''router = routers.DefaultRouter()
router.register(r'usuarios', UsuarioViewSet, basename='usuarios')
router.register(r'roles', RolViewSet, basename='roles')'''


class PingView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    def get(self, request):
        return Response({"detail": "Pong", "user": request.user.username})


urlpatterns = [
    path('admin/', admin.site.urls),


    # Auth JWT

    path("api/auth/token/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("api/auth/refresh/", TokenRefreshView.as_view(), name="token_refresh"),

    #APIS propias
    path("api/ping/", PingView.as_view()),

    path("api/", include(usuarios.urls)),

]
