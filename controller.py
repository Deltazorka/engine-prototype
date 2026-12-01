from model import CanonModel
from view import EngineView

class EngineController:
    def __init__(self):
        self.model = CanonModel()
        self.view = EngineView()

    def analyze(self, text, use_json=False):
        # 1. Ask the model to check the text
        alerts = self.model.check_contradiction(text)
        
        # 2. Tell the view to display it
        if use_json:
            self.view.display_json(alerts)
        else:
            self.view.display_text(alerts)

if __name__ == "__main__":
    # This is our DEMO text
    demo_text = "Aria walked into the forest. She drew her bow, her green eyes scanning the trees."
    
    print("--- Human-Readable Output ---")
    engine = EngineController()
    engine.analyze(demo_text, use_json=False)
    
    print("\n--- JSON Output (for scripts) ---")
    engine.analyze(demo_text, use_json=True)
