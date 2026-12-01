import json

class EngineView:
    def display_text(self, alerts):
        if not alerts:
            print("No contradictions found.")
        else:
            print("Continuity Errors:")
            for alert in alerts:
                print("- " + alert)

    def display_json(self, alerts):
        output = {"status": "warning" if alerts else "ok", "alerts": alerts}
        print(json.dumps(output, indent=2))
