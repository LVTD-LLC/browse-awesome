from django.urls import path

from apps.blog import views

app_name = "guides"

urlpatterns = [
    path("", views.guides_index, name="index"),
]
