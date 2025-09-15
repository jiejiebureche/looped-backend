from django.contrib import admin
from django.urls import path, include
# from api.views import CreateUserView
# from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView


urlpatterns = [
    path('admin/', admin.site.urls),
    path('users/', include('api.urls', namespace='api'))
    # path('api/token/', TokenObtainPairView.as_view(), name='token_ob
]
