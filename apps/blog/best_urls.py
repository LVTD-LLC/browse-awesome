from django.urls import path

from apps.blog import views

app_name = "best"

urlpatterns = [
    path("", views.best_list, name="page_list"),
    path("<slug:slug>/", views.best_detail, name="page_detail"),
]
