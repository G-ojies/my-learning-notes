"""
ChainSentry v2.1.9: Stonecover Dual-Address Router
Research Notes: Modeling the Stonecover compromise (Dec 20, 2026) offering
two distinct bc1z-style P2MR address profiles: Waystone and Hashstone.
"""
def route_stonecover_address(profile: str, addr_prefix: str = "bc1z") -> dict:
    profiles = {
        "waystone": {"allow_standalone_secp256k1": False, "requires_p521_or_shrincs": True},
        "hashstone": {"allow_standalone_secp256k1": True, "requires_p521_or_shrincs": False},
    }
    selected = profiles.get(profile.lower())
    if not selected:
        raise ValueError("Unsupported Stonecover profile. Choose 'waystone' or 'hashstone'.")
    print(f"🔀 Stonecover Route -> Profile: {profile.upper()} | Prefix: {addr_prefix} | Rules: {selected}")
    return selected

if __name__ == "__main__":
    route_stonecover_address("waystone")
    route_stonecover_address("hashstone")
