from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.screenmanager import Screen
from kivy.uix.slider import Slider

COLORS = {
    "Чёрный": (0, 0, 0, 1),
    "Красный": (1, 0, 0, 1),
    "Синий": (0, 0, 1, 1),
    "Зелёный": (0, 0.7, 0, 1),
}


class SettingsScreen(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)
        lay = BoxLayout(orientation="vertical", padding=20, spacing=15)
        lay.add_widget(Label(text="Настройки кисти", font_size=26))

        pal = BoxLayout(spacing=10)
        for name, rgba in COLORS.items():
            b = Button(text=name, background_color=rgba)
            b.bind(
                on_press=lambda i, c=rgba: setattr(
                    App.get_running_app().settings, "color", c
                )
            )
            pal.add_widget(b)
        lay.add_widget(pal)

        lay.add_widget(Label(text="Толщина кисти"))
        sl = Slider(min=1, max=20, value=3)
        sl.bind(
            value=lambda i, v: setattr(App.get_running_app().settings, "thickness", v)
        )
        lay.add_widget(sl)

        back = Button(text="Назад")
        back.bind(on_press=lambda *a: setattr(self.manager, "current", "canvas"))
        lay.add_widget(back)
        self.add_widget(lay)
