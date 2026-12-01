from model import CanonModel
from view import EngineView

class EngineController:
    def __init__(self):
        self.model = CanonModel()
        self.view = EngineView()

    def analyze(self, text, use_json=False):
        alerts = self.model.check_contradiction(text)
        
        if use_json:
            self.view.display_json(alerts)
        else:
            self.view.display_text(alerts)

if __name__ == "__main__":
    # Quick test
    test_text = "Aria walked into the forest with her green eyes. She drew her bow."
    engine = EngineController()
    
    engine.analyze(test_text)
    print("----")
    engine.analyze(test_text, use_json=True)
