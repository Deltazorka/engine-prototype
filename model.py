import json
import os

class CanonModel:
    def __init__(self, filepath="canon.json"):
        self.filepath = filepath
        self.canon = self.load_canon()

    def load_canon(self):
        if os.path.exists(self.filepath):
            with open(self.filepath, 'r') as f:
                return json.load(f)
        return {}

    def check_contradiction(self, text):
        alerts = []
        text_lower = text.lower()

        # Basic string matching for MVP
        if "aria" in text_lower:
            if "green eyes" in text_lower:
                canon_eyes = self.canon.get("Aria", {}).get("eyes", "unknown")
                alerts.append("Aria has green eyes in text, but canon says " + canon_eyes)
                
            if "bow" in text_lower:
                alerts.append("Aria is using a bow, but canon says she uses a sword")
            
        return alerts
