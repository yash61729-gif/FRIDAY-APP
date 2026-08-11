import time
import threading
import config

class HousePartyProtocolEngine:
    """
    Stark Industries MCU House Party Protocol Emergency Suite.
    Deploys all Iron Man suit armors (Mark I to Mark LXXXV) in emergency formation.
    """
    def __init__(self):
        self.armors = [
            "Mark I (Original Cave Suit)", "Mark V (Briefcase Armor)",
            "Mark VII (Avenger Assembly)", "Mark XLII (Autonomous Prehensile)",
            "Mark XLIV (Hulkbuster)", "Mark L (Bleeding Edge Nanotech)",
            "Mark LXXXV (Supreme Mark 85 Matrix)"
        ]

    def trigger_house_party_protocol(self) -> str:
        """Deploys House Party Protocol sequence."""
        def _routine():
            print(f"\n[🚨 HOUSE PARTY PROTOCOL]: ⚡ INITIATING EMERGENCY ARMOR DEPLOYMENT FOR {config.USER_NAME}!")
            for idx, armor in enumerate(self.armors):
                time.sleep(0.1)
                print(f"  • [SUIT #{idx+1} ONLINE]: 🛡️ {armor} -> DEPLOYED TO DEFENSE PERIMETER!")
            print(f"[🚨 HOUSE PARTY PROTOCOL]: ✅ ALL {len(self.armors)} STARK SUIT ARMORS ACTIVE & AIRBORNE! PERIMETER SECURE, {config.USER_NAME}! 💥\n")

        t = threading.Thread(target=_routine, daemon=True)
        t.start()
        return f"🚨 HOUSE PARTY PROTOCOL ACTIVATED, {config.USER_NAME}! All {len(self.armors)} Stark Armors (Mark I through Mark LXXXV) deployed to defense perimeter! 💥"
