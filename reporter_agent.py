import csv
from datetime import datetime

def generate_report(samples, alerts, actions):
    """Generate CSV report with all metrics."""
    filename = f"ddos_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    
    total_samples = len(samples)
    total_alerts = len(alerts)
    total_mitigations = len(actions)
    
    asr = (total_mitigations / total_alerts * 100) if total_alerts > 0 else 100.0
    detection_time = f"{total_samples}s monitored"
    false_positive_rate = 0.0  

    print("\n[Reporter Agent] Generating report...")
    print(f"  Total Samples    : {total_samples}")
    print(f"  Attacks Detected : {total_alerts}")
    print(f"  Mitigations Done : {total_mitigations}")
    print(f"  ASR              : {asr:.1f}%")

    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["timestamp", "packets_per_sec", "bytes_per_sec", "status", "action"])
        for s in samples:
            is_alert = any(a["timestamp"] == s["timestamp"] for a in alerts)
            action = "MITIGATED" if is_alert else "NONE"
            status = "ATTACK" if is_alert else "NORMAL"
            writer.writerow([s["timestamp"], s["packets_per_sec"], s["bytes_per_sec"], status, action])

    print(f"\n[Reporter] Report saved: {filename}")
    return filename

if __name__ == "__main__":
    from monitor_agent import monitor_network
    from analyzer_agent import analyze_traffic
    from mitigation_agent import mitigate_attack

    samples = monitor_network(duration=10)
    alerts = analyze_traffic(samples)
    actions = mitigate_attack(alerts)
    generate_report(samples, alerts, actions)