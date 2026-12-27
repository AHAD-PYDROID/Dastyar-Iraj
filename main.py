from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.anchorlayout import AnchorLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.core.text import LabelBase
from kivy.metrics import dp, sp
from kivy.graphics import Color, RoundedRectangle, Ellipse
from kivy.utils import get_color_from_hex

import arabic_reshaper
from bidi.algorithm import get_display

LabelBase.register(
    name="Vazir",
    fn_regular="/storage/emulated/0/Documents/Vazirmatn-Regular.ttf"
)
def fa(text):
    return get_display(arabic_reshaper.reshape(text))

class MicButton(Button):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.text = ""
        self.background_color = (0, 0, 0, 0)
        self.background_normal = ""

        with self.canvas.before:
            Color(0.05, 0.48, 0.78, 1)
            self.circle = Ellipse(pos=self.pos, size=self.size)

        with self.canvas.after:
            Color(1, 1, 1, 1)

            self.mic_body = RoundedRectangle(
                pos=(0, 0),
                size=(dp(24), dp(58)),
                radius=[dp(12)]
            )

            self.mic_stem = RoundedRectangle(
                pos=(0, 0),
                size=(dp(6), dp(22)),
                radius=[dp(3)]
            )

            self.mic_base = RoundedRectangle(
                pos=(0, 0),
                size=(dp(48), dp(6)),
                radius=[dp(3)]
            )

        self.bind(
            pos=self.draw_mic,
            size=self.draw_mic
        )

        self.draw_mic()

    def draw_mic(self, *args):
        x = self.center_x
        y = self.center_y

        self.circle.pos = self.pos
        self.circle.size = self.size

        self.mic_body.pos = (
            x - dp(12), y - dp(5)
        )

        self.mic_stem.pos = (
            x - dp(3), y - dp(27)
        )

        self.mic_base.pos = (
            x - dp(24), y - dp(35)
        )
class DastyarIraj(App):
    def build(self):
        root = BoxLayout(
            orientation="vertical",
            padding=dp(22),
            spacing=dp(12)
        )

        with root.canvas.before:
            Color(*get_color_from_hex("#101B32"))
            self.bg = RoundedRectangle(
                pos=root.pos, size=root.size, radius=[0]
            )

        root.bind(
            pos=lambda obj, val: setattr(self.bg, "pos", val),
            size=lambda obj, val: setattr(self.bg, "size", val)
        )

        title = Label(
            text=fa("دستیار ایرج"),
            font_name="Vazir",
            font_size=sp(34),
            color=(1, 1, 1, 1),
            size_hint=(1, 0.14)
        )
        root.add_widget(title)

        status = Label(
            text=fa("آماده به کار"),
            font_name="Vazir",
            font_size=sp(20),
            color=(0.45, 0.82, 1, 1),
            size_hint=(1, 0.09)
        )
        root.add_widget(status)

        mic_area = AnchorLayout(
            anchor_x="center",
            anchor_y="center"
        )
        mic_area.add_widget(
            MicButton(size_hint=(None, None), size=(dp(175), dp(175)))
        )
        root.add_widget(mic_area)

        response_title = Label(
            text=fa("پاسخ دستیار"),
            font_name="Vazir",
            font_size=sp(21),
            color=(1, 1, 1, 1),
            size_hint=(1, 0.09)
        )
        root.add_widget(response_title)

        response = Label(
            text=fa("پاسخ شما اینجا نمایش داده می‌شود"),
            font_name="Vazir",
            font_size=sp(17),
            color=(0.85, 0.9, 1, 1)
        )

        response_box = BoxLayout(
            padding=dp(12),
            size_hint=(1, 0.19)
        )

        with response_box.canvas.before:
            Color(0.13, 0.21, 0.36, 1)
            panel = RoundedRectangle(
                pos=response_box.pos,
                size=response_box.size,
                radius=[dp(16)]
            )

        response_box.bind(
            pos=lambda obj, val: setattr(panel, "pos", val),
            size=lambda obj, val: setattr(panel, "size", val)
        )

        response_box.add_widget(response)
        root.add_widget(response_box)

        play = Button(
            text=fa("▶ پخش صدا"),
            font_name="Vazir",
            font_size=sp(21),
            background_normal="",
            background_color=(0.08, 0.36, 0.58, 1),
            size_hint=(1, 0.14)
        )
        root.add_widget(play)

        return root

DastyarIraj().run()
