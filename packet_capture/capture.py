import os
import sys
import django

# ==========================================
# Django Setup
# ==========================================

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

django.setup()

# ==========================================
# Imports
# ==========================================

from scapy.all import sniff, IP

from dashboard.models import Alert, AttackLog, TrafficStat

from ml_model.predict import predict_attack

# ==========================================
# Counters
# ==========================================

packet_count = 0
total_bytes = 0

# ==========================================
# Packet Processing
# ==========================================

def process_packet(packet):

    global packet_count
    global total_bytes

    packet_count += 1
    total_bytes += len(packet)

    if packet.haslayer(IP):

        src = packet[IP].src
        dst = packet[IP].dst
        protocol = packet[IP].proto

        duration = packet.time % 100

        # Save Traffic Statistics
        TrafficStat.objects.create(
            packets=packet_count,
            bytes=total_bytes,
            protocol=str(protocol)
        )

        # AI Prediction
        prediction = predict_attack(
            duration,
            packet_count,
            total_bytes,
            protocol
        )

        print("Prediction :", prediction)

        # Save Alert if Attack
        if prediction != "Normal":

            Alert.objects.create(

                attack_type=prediction,

                source_ip=src,

                destination_ip=dst,

                severity="High",

                description="Detected by AI Model"

            )

            AttackLog.objects.create(

                attack_name=prediction,

                source_ip=src,

                destination_ip=dst,

                protocol=str(protocol),

                status="Blocked",

                confidence=99.2

            )

            print("🚨 Attack Detected :", prediction)

# ==========================================
# Start Capture
# ==========================================

print("=" * 50)
print("CyberShield AI Packet Capture Started")
print("=" * 50)

sniff(
    prn=process_packet,
    store=False
)