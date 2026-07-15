from django.urls import path

from . import views

urlpatterns = [

    # Login
    path("", views.login_page, name="login"),

    # Dashboard
    path("dashboard/", views.dashboard_page, name="dashboard"),

    # Live Dashboard API
    path("dashboard-data/", views.dashboard_data, name="dashboard_data"),

    # Network Monitor
    path("network/", views.network_monitor, name="network"),

    # AI Detection
    path("ai-detection/", views.ai_detection, name="ai_detection"),

    # Alerts
    path("alerts/", views.alerts_page, name="alerts"),

    # Reports
    path("reports/", views.reports_page, name="reports"),

    # Download PDF
    path(
        "download-report/",
        views.download_report,
        name="download_report"
    ),

]