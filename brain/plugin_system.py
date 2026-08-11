import os
import importlib.util
import config

class PluginManager:
    """
    Dynamic Skill & Plugin Architecture for J.A.R.V.I.S.
    Scans the plugins/ directory and loads custom user-written Python modules dynamically.
    Allows endless capability expansion without altering core code!
    """
    def __init__(self, plugins_dir=os.path.join(config.BASE_DIR, "plugins")):
        self.plugins_dir = plugins_dir
        self.loaded_plugins = {}
        os.makedirs(self.plugins_dir, exist_ok=True)

    def load_all_plugins(self):
        """Scans plugins/ folder and imports all valid .py plugins."""
        if not os.path.exists(self.plugins_dir):
            return

        for fname in os.listdir(self.plugins_dir):
            if fname.endswith(".py") and not fname.startswith("__"):
                plugin_name = fname[:-3]
                filepath = os.path.join(self.plugins_dir, fname)
                try:
                    spec = importlib.util.spec_from_file_location(plugin_name, filepath)
                    mod = importlib.util.module_from_spec(spec)
                    spec.loader.exec_module(mod)
                    
                    if hasattr(mod, "register_plugin"):
                        plugin_info = mod.register_plugin()
                        self.loaded_plugins[plugin_name] = {
                            "module": mod,
                            "info": plugin_info
                        }
                        print(f"[Plugin System] Loaded plugin: '{plugin_name}' ({plugin_info.get('description', '')})")
                except Exception as e:
                    print(f"[Plugin System Error] Failed loading '{fname}': {e}")

    def execute_plugin(self, plugin_name: str, command: str) -> str:
        """Executes custom function inside specified plugin module."""
        if plugin_name in self.loaded_plugins:
            mod = self.loaded_plugins[plugin_name]["module"]
            if hasattr(mod, "execute"):
                try:
                    return mod.execute(command)
                except Exception as e:
                    return f"Plugin execution error in '{plugin_name}': {e}"
        return f"Plugin '{plugin_name}' not registered."
