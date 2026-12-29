from kivy.app import App
from kivy.uix.label import Label

class TestApp(App):
    def build(self):
        return Label(text="KIVY TEST OK", font_size="28sp")

TestApp().run()