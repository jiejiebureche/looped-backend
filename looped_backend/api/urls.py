from django.urls import path
from api.views import CreateUserView, CustomAuthTokenByEmail

app_name = 'api'

urlpatterns = [
    path('api/register/', CreateUserView.as_view(), name='register_api'),
    path('api/login/', CustomAuthTokenByEmail.as_view(), name='login_api'),
]
