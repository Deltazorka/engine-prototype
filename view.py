import json

class EngineView:
    def display_text(self, alerts):
        if not alerts:
            print("✅ No contradictions found.")
        else:
            print("⚠️ CONTINUITY ERRORS DETECTED:")
            for alert in alerts:
                print(f" - {alert}")

    def display_json(self, alerts):
        # Simulates the programmatic --json output
        output = {"status": "warning" if alerts else "ok", "alerts": alerts}
        print(json.dumps(output, indent=2))
