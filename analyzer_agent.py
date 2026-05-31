from monitor_agent import monitor_network

PACKET_THRESHOLD = 100  
BYTE_THRESHOLD = 100000  

def analyze_traffic(samples):
    """Analyze samples and detect DDoS attack."""
    print("\n[Analyzer Agent] Analyzing traffic...")
    
    alerts = []
    for sample in samples:
        is_attack = False
        reason = ""
        
        if sample["packets_per_sec"] > PACKET_THRESHOLD:
            is_attack = True
            reason = f"High packet rate: {sample['packets_per_sec']} pkt/s"
        elif sample["bytes_per_sec"] > BYTE_THRESHOLD:
            is_attack = True
            reason = f"High byte rate: {sample['bytes_per_sec']} B/s"
        
        status = " ATTACK" if is_attack else " NORMAL"
        print(f"[Analyzer] {sample['timestamp']} | {status} {reason}")
        
        if is_attack:
            alerts.append({**sample, "reason": reason})
    
    print(f"\n[Analyzer] Total alerts: {len(alerts)}/{len(samples)} samples")
    return alerts

if __name__ == "__main__":
    samples = monitor_network(duration=10)
    alerts = analyze_traffic(samples)