from django.contrib import admin
from .models import Device, Alert, AttackLog, TrafficStat, AIPrediction


@admin.register(Device)
class DeviceAdmin(admin.ModelAdmin):
    list_display = (
        "hostname",
        "ip_address",
        "operating_system",
        "status",
        "added_on",
    )
    search_fields = ("hostname", "ip_address")


@admin.register(Alert)
class AlertAdmin(admin.ModelAdmin):
    list_display = (
        "attack_type",
        "source_ip",
        "destination_ip",
        "severity",
        "detected_at",
    )
    list_filter = ("severity", "attack_type")
    search_fields = ("source_ip", "destination_ip")


@admin.register(AttackLog)
class AttackLogAdmin(admin.ModelAdmin):
    list_display = (
        "timestamp",
        "attack_name",
        "source_ip",
        "destination_ip",
        "protocol",
        "status",
        "confidence",
    )
    list_filter = ("status", "attack_name")
    search_fields = ("source_ip", "destination_ip")


@admin.register(TrafficStat)
class TrafficStatAdmin(admin.ModelAdmin):
    list_display = (
        "timestamp",
        "packets",
        "bytes",
        "protocol",
    )


@admin.register(AIPrediction)
class AIPredictionAdmin(admin.ModelAdmin):
    list_display = (
        "timestamp",
        "source_ip",
        "prediction",
        "confidence",
    )