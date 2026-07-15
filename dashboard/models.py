from django.db import models


# ==========================================
# Device Model
# ==========================================

class Device(models.Model):

    hostname = models.CharField(max_length=100)

    ip_address = models.GenericIPAddressField(unique=True)

    mac_address = models.CharField(max_length=50)

    operating_system = models.CharField(max_length=100)

    status = models.CharField(
        max_length=20,
        default="Online"
    )

    added_on = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.hostname


# ==========================================
# Alert Model
# ==========================================

class Alert(models.Model):

    attack_type = models.CharField(max_length=100)

    source_ip = models.GenericIPAddressField()

    destination_ip = models.GenericIPAddressField()

    severity = models.CharField(
        max_length=20,
        choices=[
            ("Low", "Low"),
            ("Medium", "Medium"),
            ("High", "High"),
            ("Critical", "Critical"),
        ],
        default="Medium"
    )

    description = models.TextField(blank=True)

    detected_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.attack_type} - {self.source_ip}"


# ==========================================
# Attack Log Model
# ==========================================

class AttackLog(models.Model):

    timestamp = models.DateTimeField(auto_now_add=True)

    attack_name = models.CharField(max_length=100)

    source_ip = models.GenericIPAddressField()

    destination_ip = models.GenericIPAddressField(
    null=True,
    blank=True,
    default="0.0.0.0"
)

    protocol = models.CharField(max_length=20)

    status = models.CharField(
        max_length=30,
        default="Blocked"
    )

    confidence = models.FloatField(default=0.0)

    def __str__(self):
        return f"{self.attack_name} ({self.source_ip})"


# ==========================================
# Live Network Traffic
# ==========================================

class TrafficStat(models.Model):

    timestamp = models.DateTimeField(auto_now_add=True)

    packets = models.IntegerField(default=0)

    bytes = models.IntegerField(default=0)

    protocol = models.CharField(
        max_length=20,
        default="TCP"
    )

    def __str__(self):
        return f"{self.timestamp} - {self.packets} Packets"


# ==========================================
# AI Prediction History
# ==========================================

class AIPrediction(models.Model):

    timestamp = models.DateTimeField(auto_now_add=True)

    source_ip = models.GenericIPAddressField()

    prediction = models.CharField(max_length=100)

    confidence = models.FloatField()

    def __str__(self):
        return f"{self.prediction} ({self.confidence}%)"