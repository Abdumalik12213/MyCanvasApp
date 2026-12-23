from kivy.app import App
from kivy.uix.screenmanager import ScreenManager

from data.settings import Settings
from screens.canvas_screen import CanvasScreen
from screens.settings_screen import SettingsScreen


class MyCanvasApp(App):
    def build(self):
        self.title = "Мой холст"
        self.settings = Settings()
        m = ScreenManager()
        m.add_widget(CanvasScreen(name="canvas"))
        m.add_widget(SettingsScreen(name="settings"))
        return m


if __name__ == "__main__":
    MyCanvasApp().run()
