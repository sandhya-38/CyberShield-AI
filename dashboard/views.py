from django.shortcuts import render, redirect
from django.http import JsonResponse, HttpResponse
from .models import Device, Alert, AttackLog, TrafficStat
import os

from reportlab.platypus import SimpleDocTemplate, Table, TableStyle
from reportlab.lib import colors


# ==========================================
# Login Page
# ==========================================

def login_page(request):

    if request.method == "POST":
        return redirect("dashboard")

    return render(request, "cybershield_login.html")


# ==========================================
# Dashboard
# ==========================================

def dashboard_page(request):

    traffic = TrafficStat.objects.order_by("-timestamp")[:7]
    traffic = list(traffic)[::-1]

    traffic_data = [t.packets for t in traffic]

    if not traffic_data:
        traffic_data = [0, 0, 0, 0, 0, 0, 0]

    context = {

        "total_devices": Device.objects.count(),

        "total_alerts": Alert.objects.count(),

        "total_logs": AttackLog.objects.count(),

        "alerts": Alert.objects.order_by("-detected_at")[:10],

        "attack_logs": AttackLog.objects.order_by("-timestamp")[:10],

        "traffic_data": traffic_data,

        "attack_labels": [
            "Port Scan",
            "Brute Force",
            "DDoS",
            "Normal"
        ],

        "attack_values": [

            Alert.objects.filter(attack_type="Port Scan").count(),

            Alert.objects.filter(attack_type="Brute Force").count(),

            Alert.objects.filter(attack_type="DDoS").count(),

            Alert.objects.filter(attack_type="Normal").count(),

        ]

    }

    return render(request, "security_dashboard.html", context)


# ==========================================
# Live Dashboard API
# ==========================================

def dashboard_data(request):

    latest_alerts = Alert.objects.order_by("-detected_at")[:5]

    alert_list = []

    for alert in latest_alerts:

        alert_list.append({

            "attack": alert.attack_type,

            "ip": alert.source_ip,

            "severity": alert.severity,

            "time": alert.detected_at.strftime("%H:%M:%S")

        })

    attack_labels = [

        "Port Scan",

        "Brute Force",

        "DDoS",

        "Normal"

    ]

    attack_values = [

        Alert.objects.filter(attack_type="Port Scan").count(),

        Alert.objects.filter(attack_type="Brute Force").count(),

        Alert.objects.filter(attack_type="DDoS").count(),

        Alert.objects.filter(attack_type="Normal").count(),

    ]

    traffic = TrafficStat.objects.order_by("-timestamp")[:7]
    traffic = list(traffic)[::-1]

    traffic_data = [t.packets for t in traffic]

    if not traffic_data:
        traffic_data = [0, 0, 0, 0, 0, 0, 0]

    data = {

        "devices": Device.objects.count(),

        "alerts": Alert.objects.count(),

        "logs": AttackLog.objects.count(),

        "latest_alerts": alert_list,

        "attack_labels": attack_labels,

        "attack_values": attack_values,

        "traffic_data": traffic_data,

    }

    return JsonResponse(data)


# ==========================================
# Network Monitor
# ==========================================

def network_monitor(request):

    log_file = "packet_capture/traffic_logs/packets.log"

    packets = []

    if os.path.exists(log_file):

        with open(log_file, "r") as file:

            packets = file.readlines()[-50:]

    return render(

        request,

        "network_monitor.html",

        {

            "packets": packets[::-1]

        }

    )


# ==========================================
# AI Detection
# ==========================================

def ai_detection(request):

    predictions = AttackLog.objects.order_by("-timestamp")[:20]

    return render(

        request,

        "ai_detection.html",

        {

            "predictions": predictions

        }

    )


# ==========================================
# Alerts
# ==========================================

def alerts_page(request):

    alerts = Alert.objects.order_by("-detected_at")

    return render(

        request,

        "alerts.html",

        {

            "alerts": alerts

        }

    )


# ==========================================
# Reports
# ==========================================

def reports_page(request):

    attack_logs = AttackLog.objects.order_by("-timestamp")

    return render(

        request,

        "reports.html",

        {

            "attack_logs": attack_logs

        }

    )


# ==========================================
# Download PDF
# ==========================================

def download_report(request):

    response = HttpResponse(content_type="application/pdf")

    response["Content-Disposition"] = 'attachment; filename="CyberShield_Report.pdf"'

    doc = SimpleDocTemplate(response)

    data = [[

        "Time",

        "Attack",

        "Source IP",

        "Destination IP",

        "Protocol",

        "Status"

    ]]

    logs = AttackLog.objects.all()

    for log in logs:

        data.append([

            str(log.timestamp),

            log.attack_name,

            log.source_ip,

            log.destination_ip,

            log.protocol,

            log.status

        ])

    table = Table(data)

    table.setStyle(TableStyle([

        ("BACKGROUND", (0, 0), (-1, 0), colors.darkblue),

        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),

        ("GRID", (0, 0), (-1, -1), 1, colors.black),

        ("BACKGROUND", (0, 1), (-1, -1), colors.beige),

        ("BOTTOMPADDING", (0, 0), (-1, 0), 12),

    ]))

    doc.build([table])

    return response