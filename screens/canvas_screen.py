from kivy.app import App
from kivy.graphics import Color, Line, Rectangle
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.screenmanager import Screen
from kivy.uix.widget import Widget


class CanvasWidget(Widget):
    def __init__(self, **kw):
        super().__init__(**kw)
        self.line = None
        with self.canvas.before:
            Color(1, 1, 1, 1)
            self.rect = Rectangle(pos=self.pos, size=self.size)
        self.bind(pos=self._upd, size=self._upd)

    def _upd(self, *a):
        self.rect.pos, self.rect.size = self.pos, self.size

    def on_touch_down(self, t):
        if self.collide_point(*t.pos):
            s = App.get_running_app().settings
            with self.canvas:
                Color(*s.color)
                self.line = Line(points=[t.x, t.y], width=s.thickness)
            return True

    def on_touch_move(self, t):
        if self.line and self.collide_point(*t.pos):
            self.line.points += [t.x, t.y]
            return True

    def on_touch_up(self, t):
        self.line = None

    def clear(self):
        self.canvas.clear()
        with self.canvas.before:
            Color(1, 1, 1, 1)
            self.rect = Rectangle(pos=self.pos, size=self.size)


class CanvasScreen(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)
        lay = BoxLayout(orientation="vertical", padding=10, spacing=10)
        self.canvas_widget = CanvasWidget()
        bar = BoxLayout(size_hint_y=0.12, spacing=10)
        b1 = Button(text="Очистить")
        b2 = Button(text="Настройки")
        b1.bind(on_press=lambda *a: self.canvas_widget.clear())
        b2.bind(on_press=lambda *a: setattr(self.manager, "current", "settings"))
        bar.add_widget(b1)
        bar.add_widget(b2)
        lay.add_widget(self.canvas_widget)
        lay.add_widget(bar)
        self.add_widget(lay)
