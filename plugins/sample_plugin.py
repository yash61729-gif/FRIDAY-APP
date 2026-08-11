"""
Sample JARVIS Plugin Template
Users can drop any python file in plugins/ to add custom skills endlessly!
"""

def register_plugin():
    return {
        "name": "sample_plugin",
        "description": "Custom user skill extension plugin"
    }

def execute(command_string: str) -> str:
    return f"Custom plugin executed with parameter: '{command_string}'"
