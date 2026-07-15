from django.core.mail import send_mail
from django.conf import settings


def send_attack_alert(attack_type, source_ip):

    subject = "🚨 CyberShield-AI Security Alert"

    message = f"""

Attack Detected

Attack Type : {attack_type}

Source IP : {source_ip}

Please check the dashboard immediately.

"""

    send_mail(

        subject,

        message,

        settings.DEFAULT_FROM_EMAIL,

        [settings.DEFAULT_FROM_EMAIL],

        fail_silently=False,

    )

    print("✅ Email Alert Sent")