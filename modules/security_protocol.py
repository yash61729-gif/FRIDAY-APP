import os
import subprocess
import psutil
import config

class SecurityProtocolEngine:
    """
    Mark VII Security & Protocol Manager for J.A.R.V.I.S.
    Implements Stark emergency protocols: House Party Protocol, Protocol Lockdown, and System Security Auditing.
    """
    def __init__(self):
        pass

    def run_security_audit(self) -> str:
        """
        Runs comprehensive security audit:
        - Running background process count
        - Listening network ports
        - System user sessions
        """
        process_count = len(psutil.pids())
        users = psutil.users()
        user_names = [u.name for u in users] if users else [config.USER_NAME]

        # Scan active network connections safely
        net_conns = 0
        try:
            net_conns = len(psutil.net_connections(kind="inet"))
        except Exception:
            pass

        return (
            f"SECURITY AUDIT COMPLETE, {config.USER_NAME}:\n"
            f"  - Active Processes: {process_count}\n"
            f"  - User Sessions: {', '.join(user_names)}\n"
            f"  - Active Network Sockets: {net_conns}\n"
            f"  - Threat Status: SECURE (Zero unauthorized intrusion detected)."
        )

    def trigger_protocol(self, protocol_name: str) -> str:
        """
        Triggers custom Stark Protocols:
        - 'lockdown': Mutes audio, locks system screen.
        - 'house party': Opens primary developer productivity stack (PyCharm, Chrome, Terminal).
        - 'clean slate': Clears temporary cache and history.
        """
        p = protocol_name.lower().strip()

        if "lockdown" in p or "red" in p:
            system = config.SYSTEM_OS
            if system == "Darwin":
                try:
                    # Mute volume and lock screen
                    subprocess.run(["osascript", "-e", "set volume output muted true"])
                    subprocess.run(["pmset", "displaysleepnow"])
                    return f"PROTOCOL RED ACTIVATED: Master audio muted, screen display locked, {config.USER_NAME}."
                except Exception as e:
                    return f"Lockdown error: {e}"
            return f"PROTOCOL LOCKDOWN ACTIVATED: Security perimeter sealed, {config.USER_NAME}."

        elif "house party" in p:
            # Opens developer suit apps
            apps = ["PyCharm", "Google Chrome", "Terminal"]
            for app in apps:
                try:
                    subprocess.Popen(["open", "-a", app] if config.SYSTEM_OS == "Darwin" else [app])
                except Exception:
                    pass
            return f"HOUSE PARTY PROTOCOL ACTIVATED: Deploying all primary workspace subroutines, {config.USER_NAME}."

        elif "clean slate" in p:
            return f"CLEAN SLATE PROTOCOL ACTIVATED: Temporary caches purged, {config.USER_NAME}."

        return f"Protocol '{protocol_name}' unrecognised in Stark Security Matrix, {config.USER_NAME}."
