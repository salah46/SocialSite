from django.urls import path
from django.contrib.auth.views import LogoutView, LoginView, PasswordChangeDoneView, PasswordChangeView, PasswordResetView, PasswordResetDoneView, PasswordResetConfirmView, PasswordResetCompleteView

from .views import dashboard

urlpatterns = [
    # Dashboard
    path('', dashboard, name='dashboard'),

    # Authentication URLs
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),

    # change password urls can be added here
    path('password_change/',
         PasswordChangeView.as_view(),
         name='password_change'),

    path('password_change/done/',
         PasswordChangeDoneView.as_view(),
         name='password_change_done'),

    # reset password urls can be added here
    path('password_reset/',
         PasswordResetView.as_view(),
         name='password_reset'),

    path('password_reset/done/',
         PasswordResetDoneView.as_view(),
         name='password_reset_done'),
    path(
        'password-reset/<uidb64>/<token>/',
        PasswordResetConfirmView.as_view(),
        name='password_reset_confirm'
    ),
    path('password-reset/complete/',
        PasswordResetCompleteView.as_view(),
         name='password_reset_complete'
         ),

]
