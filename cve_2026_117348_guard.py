"""
ChainSentry v2.2.0: CVE-2026-117348 Orphanage Stall Guard
Research Notes: Enforcing Bitcoin Core patch baselines (30.5+, 31.3+, 32.1+)
against duplicate orphan announcement DoS stalls (12+ sec freeze per message).
"""
def check_orphan_dos_vulnerability(core_version: tuple) -> bool:
    major, minor = core_version
    print(f"🛡️ Checking Bitcoin Core {major}.{minor} against CVE-2026-117348...")

    if major == 29:
        print("🚨 VULNERABLE (EOL): Bitcoin Core 29.x is discontinued and unpatched!")
        return False
    if (major == 30 and minor < 5) or (major == 31 and minor < 3) or (major == 32 and minor < 1):
        print(f"🚨 VULNERABLE: Core {major}.{minor} is exposed to duplicate orphan stall DoS.")
        print(" -> Action: Upgrade to 30.5+, 31.3+, or 32.1+ immediately.")
        return False

    print("✅ Node is patched against CVE-2026-117348 duplicate orphan stalls.")
    return True

if __name__ == "__main__":
    check_orphan_dos_vulnerability((31, 2))
    check_orphan_dos_vulnerability((32, 1))
