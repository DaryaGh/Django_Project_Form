from django.urls import path
from .views import *

urlpatterns = [
    path('Form/', form_create, name='form_create'),
    path('success/', success_page, name='success_page'),
]