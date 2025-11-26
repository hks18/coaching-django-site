
from django.urls import path
from .views import signup_view, login_view, center_login_view, home_view

urlpatterns = [
    path('', signup_view, name='signup'),                 # first page = signup
    path('login/', login_view, name='login'),             # user login page
    path('center-login/', center_login_view, name='center_login'), # center owner login page
    path('home/', home_view, name='home'),                # home page
]
