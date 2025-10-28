import os

def respond_to_threat(alert):
    print(f"⚠️ Threat detected from {alert['source_ip']}")
    os.system(f"ufw deny from {alert['source_ip']}")
    print(f"🚫 Blocked {alert['source_ip']} using UFW")
