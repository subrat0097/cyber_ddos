from datetime import datetime

def mitigate_attack(alerts, target_ip="192.168.56.102"):
    """Simulate mitigation actions for detected attacks."""
    print("\n[Mitigation Agent] Starting mitigation check...")
    
    if not alerts:
        print("[Mitigation] No attacks detected. No action needed.")
        return []

    actions = []
    for alert in alerts:
        timestamp = datetime.now().isoformat()
        action = {
            "timestamp": timestamp,
            "target_ip": target_ip,
            "reason": alert["reason"],
            "action_taken": "BLOCK_IP_SIMULATED",
            "status": "MITIGATED"
        }
        print(f"[Mitigation] Action taken at {timestamp} | Reason: {alert['reason']}")
        actions.append(action)

    print(f"\n[Mitigation] Total mitigations: {len(actions)}")
    return actions

if __name__ == "__main__":
    fake_alerts = [{
        "timestamp": datetime.now().isoformat(),
        "packets_per_sec": 1500,
        "bytes_per_sec": 2000000,
        "reason": "High packet rate: 1500 pkt/s"
    }]
    from datetime import datetime
    mitigate_attack(fake_alerts)