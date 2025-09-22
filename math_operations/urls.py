from django.urls import path
from . import views

app_name = "math_operations"

urlpatterns = [
    path("", views.math_form, name="math_form"),
    path("result/", views.math_result, name="math_result"),
]
