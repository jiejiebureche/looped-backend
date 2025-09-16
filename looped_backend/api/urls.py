from django.urls import path
from api.views import CreateUserView, CustomAuthTokenByEmail, ActivateUserView

app_name = "api"

urlpatterns = [
    path("api/register/", CreateUserView.as_view(), name="register"),
    path("api/login/", CustomAuthTokenByEmail.as_view(), name="login"),
    path("api/activate/<uidb64>/<token>/", ActivateUserView.as_view(), name="activate"),
]
