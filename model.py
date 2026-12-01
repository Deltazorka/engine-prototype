import json
import os

class CanonModel:
    def __init__(self, filepath="canon.json"):
        self.filepath = filepath
        self.canon = self.load_canon()

    def load_canon(self):
        """Loads the story facts from the JSON file."""
        if os.path.exists(self.filepath):
            with open(self.filepath, 'r') as f:
                return json.load(f)
        return {}

    def check_contradiction(self, text):
        """Uses basic string matching (direct word weights) to find errors."""
        alerts = []
        text_lower = text.lower()

        # Check if Aria is in the text and if her eye color is wrong
        if "aria" in text_lower:
            if "green eyes" in text_lower:
                canon_eyes = self.canon.get("Aria", {}).get("eyes", "unknown")
                alerts.append(f"Alert: Aria's eye color changed. Canon says {canon_eyes}, but text says green.")
                
        # Check if Aria is using a weapon she shouldn't have
        if "aria" in text_lower and "bow" in text_lower:
            canon_weapon = self.canon.get("Aria", {}).get("weapon", "unknown")
            alerts.append(f"Alert: Aria is using a bow. Canon says she uses a {canon_weapon}.")
            
        return alerts
