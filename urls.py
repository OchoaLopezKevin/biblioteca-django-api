from django.contrib import admin
from django.urls import path, include
from .jwt_views import CustomTokenObtainPairView
from libros import web_views
from django.urls import path, include
from graphene_django.views import GraphQLView
from django.views.decorators.csrf import csrf_exempt

urlpatterns = [
    # Admin de Django
    path('admin/', admin.site.urls),
    
    # 🔐 AGREGAR ESTA LÍNEA para el Login Social
    path('accounts/', include('allauth.urls')),
    
    # URLs de la API
    path('api/', include('libros.api_urls')),
    path('auth/jwt/login/', CustomTokenObtainPairView.as_view(), name='jwt_login'),
    path('o/', include('oauth2_provider.urls', namespace='oauth2_provider')),
    
    # Vistas Web
    path('', web_views.home, name='home'),
    path('oauth/login/', web_views.oauth_login, name='oauth_login'),
    path('login/jwt/', web_views.jwt_login_page, name='jwt_login_page'),
    path('o/', include('oauth2_provider.urls', namespace='oauth2_provider')),
    path('graphql/', csrf_exempt(GraphQLView.as_view(graphiql=True))),
]
