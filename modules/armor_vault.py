import config

class IronManArmorVault:
    """
    Stark Industries Iron Man Armor Vault Manager.
    Displays suit specifications, weapons payload, and nanotech power status.
    """
    def __init__(self):
        self.suits = {
            "mark 3": {
                "name": "Mark III (Classic Gold & Red)",
                "weapons": "Twin Repulsors, Shoulder Missiles",
                "arc_core": "Paladium Core (Generation 1)",
                "status": "Archived in Hall of Armor"
            },
            "mark 42": {
                "name": "Mark XLII (Autonomous Prehensile Propulsion)",
                "weapons": "Repulsors, Unibeam, Micro-missiles",
                "arc_core": "Vibranium Core",
                "status": "Ready for Deploy"
            },
            "hulkbuster": {
                "name": "Mark XLIV (Hulkbuster Heavy Duty)",
                "weapons": "Heavy Jackhammer Arm, Plasma Cannons",
                "arc_core": "Multi-Arc Reactor Array (11 Cores)",
                "status": "Orbital Station Veronica Standing By"
            },
            "mark 50": {
                "name": "Mark L (Nanotech Suit)",
                "weapons": "Nanotech Energy Blades, Battering Rams, Shielding",
                "arc_core": "Nanotech Arc Housing",
                "status": "Deployed"
            },
            "mark 85": {
                "name": "Mark LXXXV (Ultimate Nanotech Armor)",
                "weapons": "Lightning Refocusers, Infinity Gauntlet Matrix, Holo-Shields",
                "arc_core": "Supercharged Quantum Arc Core",
                "status": "PRIMARY ACTIVE SUIT"
            }
        }

    def get_armor_specs(self, suit_query: str) -> str:
        """Reports suit telemetry."""
        q = suit_query.lower().strip()
        for key, info in self.suits.items():
            if key in q:
                return (
                    f"STARK ARMOR VAULT - TELEMETRY [{info['name']}]:\n"
                    f"  - Primary Weapons: {info['weapons']}\n"
                    f"  - Power Core: {info['arc_core']}\n"
                    f"  - Suit Status: {info['status']}"
                )

        # Default report
        return (
            f"STARK ARMOR VAULT REPORT ({len(self.suits)} Suits Available):\n"
            f"  - Active Suit: Mark LXXXV (Ultimate Nanotech Armor)\n"
            f"  - Heavy Ordnance: Hulkbuster Mark XLIV (Veronica Orbital Satellite Ready)\n"
            f"  - Tactical Defense: Mark L Nanotech Array Active."
        )
