from django.urls import path
from . import views

urlpatterns = [
    path("fibonacci/", views.calculate_fibonacci, name="calculate_fibonacci"),
    path("prime/", views.calculate_prime, name="calculate_prime"),
    path("summatory/", views.calculate_summatory, name="calculate_summatory"),
    path("result/", views.get_task_result, name="get_task_result"),
]