import psutil
import time
from datetime import datetime

def monitor_network(duration=10, interval=1):
    """Monitor network traffic and return stats."""
    print(f"[Monitor Agent] Starting network monitoring for {duration}s...")
    
    baseline = psutil.net_io_counters()
    time.sleep(interval)
    
    samples = []
    for i in range(duration):
        current = psutil.net_io_counters()
        packets_per_sec = current.packets_recv - baseline.packets_recv
        bytes_per_sec = current.bytes_recv - baseline.bytes_recv
        
        sample = {
            "timestamp": datetime.now().isoformat(),
            "packets_per_sec": packets_per_sec,
            "bytes_per_sec": bytes_per_sec,
            "total_packets": current.packets_recv
        }
        samples.append(sample)
        print(f"[Monitor] t={i+1}s | Packets/s: {packets_per_sec} | Bytes/s: {bytes_per_sec}")
        
        baseline = current
        time.sleep(interval)
    
    return samples

if __name__ == "__main__":
    stats = monitor_network(duration=60)
    print(f"\n[Monitor Agent] Collected {len(stats)} samples.")