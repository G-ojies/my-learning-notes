"""
ChainSentry v2.2.7: Pre-BIP31 Queue & Non-Linux TCP Urgent Guard
Research Notes: Modeling defenses against CVE-2026-117349 (unbounded announcement
queues on paused pre-BIP31 peers) and CVE-2026-117350 (TCP urgent OOB data memory
growth on non-Linux platforms).
"""
def audit_peer_queue_and_socket(peer_bip31: bool, is_paused: bool, queue_size: int, platform: str, tcp_oob_bytes: int) -> bool:
    print(f"🛡️ Auditing Peer | BIP31: {peer_bip31} | Paused: {is_paused} | Queue: {queue_size} | OS: {platform}")
    safe = True

    if not peer_bip31 and is_paused and queue_size > 1000:
        print("🚨 CVE-2026-117349 Alert: Unbounded queue growth on paused pre-BIP31 peer. Dropping peer!")
        safe = False

    if platform.lower() != "linux" and tcp_oob_bytes > 0:
        print(f"🚨 CVE-2026-117350 Alert: Received {tcp_oob_bytes}B TCP urgent data on {platform}. Resetting socket!")
        safe = False

    if safe:
        print("✅ Peer queue and socket state within safe bounds.")
    return safe

if __name__ == "__main__":
    audit_peer_queue_and_socket(peer_bip31=False, is_paused=True, queue_size=2500, platform="linux", tcp_oob_bytes=0)
    audit_peer_queue_and_socket(peer_bip31=True, is_paused=False, queue_size=120, platform="darwin", tcp_oob_bytes=64)
    audit_peer_queue_and_socket(peer_bip31=True, is_paused=False, queue_size=50, platform="linux", tcp_oob_bytes=0)
