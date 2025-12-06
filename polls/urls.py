from django.urls import path

from . import views

urlpatterns = [
    path('inicial', views.inicial, name='inicial'),
    path('usuarios', views.usuarios, name='usuarios'),
    path("", views.index, name="index"),
]