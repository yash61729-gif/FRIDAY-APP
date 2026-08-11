import json
import os
import datetime
import config

class KnowledgeGraphMemory:
    """
    Stark Enterprise Knowledge Graph Memory for J.A.R.V.I.S.
    Stores structured knowledge entities, code snippets, web caches, and user facts.
    """
    def __init__(self, filepath=os.path.join(config.DATA_DIR, "knowledge_graph.json")):
        self.filepath = filepath
        self.graph = {
            "entities": {},
            "code_snippets": {},
            "web_cache": {},
            "user_preferences": {
                "owner": config.USER_NAME,
                "security_clearance": "Level 10 Alpha",
                "favorite_apps": ["PyCharm", "Chrome", "Terminal"],
                "ui_theme": "Stark Gold & Arc Blue"
            }
        }
        self.load_graph()

    def load_graph(self):
        """Loads knowledge graph from disk."""
        if os.path.exists(self.filepath):
            try:
                with open(self.filepath, "r", encoding="utf-8") as f:
                    loaded = json.load(f)
                    self.graph.update(loaded)
            except Exception as e:
                print(f"[Knowledge Graph] Load error: {e}")

    def save_graph(self):
        """Saves graph to disk."""
        try:
            with open(self.filepath, "w", encoding="utf-8") as f:
                json.dump(self.graph, f, indent=4)
        except Exception as e:
            print(f"[Knowledge Graph] Save error: {e}")

    def add_entity(self, name: str, category: str, details: dict):
        """Adds or updates entity in knowledge graph."""
        self.graph["entities"][name.lower()] = {
            "category": category,
            "details": details,
            "updated_at": datetime.datetime.now().isoformat()
        }
        self.save_graph()

    def query_entity(self, name: str) -> dict:
        """Retrieves entity details from knowledge graph."""
        return self.graph["entities"].get(name.lower(), {})

    def add_code_snippet(self, title: str, code: str, language: str = "python"):
        """Stores reusable code snippet in knowledge database."""
        self.graph["code_snippets"][title.lower()] = {
            "code": code,
            "language": language,
            "created_at": datetime.datetime.now().isoformat()
        }
        self.save_graph()

    def search_knowledge(self, query: str) -> str:
        """Searches across entities, snippets, and preferences."""
        q = query.lower()
        matches = []
        for name, data in self.graph["entities"].items():
            if q in name or q in str(data):
                matches.append(f"Entity '{name}' ({data.get('category', '')}): {data.get('details')}")

        for title, data in self.graph["code_snippets"].items():
            if q in title:
                matches.append(f"Code Snippet '{title}' ({data.get('language')}):\n{data.get('code')}")

        if matches:
            return f"Knowledge Graph Search Results:\n" + "\n---\n".join(matches)
        return f"No matches found in local knowledge graph for '{query}', {config.USER_NAME}."
