from django.urls import path
from . import views

app_name = "reports"

urlpatterns = [
    path("", views.report_list, name="report_list"), 
    path("submit/", views.submit_report, name="submit_report"),
    ]

