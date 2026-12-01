from kivy.app import App
from kivy.core.window import Window
from kivy.metrics import dp, sp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.scrollview import ScrollView
from kivy.graphics import Color, RoundedRectangle
from kivy.utils import get_color_from_hex

BG = get_color_from_hex("#080B12")
CARD = get_color_from_hex("#111827")
BLUE = get_color_from_hex("#2589FF")
WHITE = get_color_from_hex("#F3F6FC")
GRAY = get_color_from_hex("#8995A8")
GREEN = get_color_from_hex("#25D695")
YELLOW = get_color_from_hex("#EAB308")
RED = get_color_from_hex("#EF4444")

Window.clearcolor = BG


class Card(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        with self.canvas.before:
            Color(*CARD)
            self.bg = RoundedRectangle(pos=self.pos, size=self.size, radius=[dp(16)])
        self.bind(pos=self._sync, size=self._sync)

    def _sync(self, *_):
        self.bg.pos = self.pos
        self.bg.size = self.size


class TRButton(Button):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.background_normal = ""
        self.background_down = ""
        self.background_color = BLUE
        self.color = WHITE
        self.size_hint_y = None
        self.height = dp(46)


class TrigerRAM(App):
    def build(self):
        self.title = "TRIGER RAM"
        self.messages = []
        self.root_box = BoxLayout(orientation="vertical", padding=dp(12), spacing=dp(8))

        header = BoxLayout(size_hint_y=None, height=dp(54))
        header.add_widget(Label(text="[b]TRIGER RAM[/b]", markup=True, font_size=sp(22), color=WHITE))
        self.signal = Label(text="● OFFLINE", color=RED, size_hint_x=None, width=dp(110))
        header.add_widget(self.signal)
        self.root_box.add_widget(header)

        self.pages = BoxLayout()
        self.root_box.add_widget(self.pages)

        nav = GridLayout(cols=4, size_hint_y=None, height=dp(52), spacing=dp(4))
        for name in ("Чатҳо", "Наздик", "Файлҳо", "Профил"):
            b = Button(text=name, font_size=sp(11), background_normal="", background_color=CARD, color=WHITE)
            b.bind(on_release=lambda inst, p=name: self.show_page(p))
            nav.add_widget(b)
        self.root_box.add_widget(nav)
        self.show_page("Чатҳо")
        return self.root_box

    def show_page(self, page):
        self.pages.clear_widgets()
        if page == "Чатҳо":
            self.chat_page()
        elif page == "Наздик":
            self.nearby_page()
        elif page == "Файлҳо":
            self.simple_page("Файлҳо", "Интиқоли файлҳо дар марҳилаи пайвастшавӣ илова мешавад.")
        else:
            self.simple_page("Профил", "Корбари TRIGER RAM")

    def chat_page(self):
        box = BoxLayout(orientation="vertical", spacing=dp(8))
        box.add_widget(Label(text="Паёмҳо", color=WHITE, font_size=sp(22), size_hint_y=None, height=dp(36)))
        self.chat_log = Label(text="Паёмҳо ҳоло танҳо дар ҳамин экран намоиш дода мешаванд.\nПайвасти воқеии телефонҳо ҳанӯз фаъол нест.", color=GRAY, halign="left", valign="top", size_hint_y=None)
        self.chat_log.bind(texture_size=lambda inst, val: setattr(inst, "height", val[1]))
        scroll = ScrollView()
        scroll.add_widget(self.chat_log)
        box.add_widget(scroll)
        self.msg_input = TextInput(hint_text="Паёми худро нависед...", multiline=False, size_hint_y=None, height=dp(46))
        box.add_widget(self.msg_input)
        send = TRButton(text="Фиристодан")
        send.bind(on_release=self.add_local_message)
        box.add_widget(send)
        self.pages.add_widget(box)

    def add_local_message(self, *_):
        text = self.msg_input.text.strip()
        if not text:
            return
        self.messages.append(text)
        self.chat_log.text += "\n\nШумо: " + text + "   ✓"
        self.msg_input.text = ""

    def nearby_page(self):
        box = BoxLayout(orientation="vertical", spacing=dp(10))
        box.add_widget(Label(text="Дастгоҳҳои наздик", color=WHITE, font_size=sp(22), size_hint_y=None, height=dp(40)))
        box.add_widget(Label(text="Wi-Fi Direct ва Bluetooth барои версияи навбатӣ омода карда мешаванд.", color=GRAY))
        box.add_widget(Label(text="Сигнал: ҳоло маълум нест", color=YELLOW))
        box.add_widget(TRButton(text="Ҷустуҷӯи дастгоҳҳо (ҳоло намоишӣ)", on_release=lambda *_: self.set_status()))
        self.pages.add_widget(box)

    def set_status(self):
        self.signal.text = "● OFFLINE"
        self.signal.color = RED

    def simple_page(self, title, description):
        box = BoxLayout(orientation="vertical")
        box.add_widget(Label(text=title, color=WHITE, font_size=sp(22)))
        box.add_widget(Label(text=description, color=GRAY))
        self.pages.add_widget(box)


if __name__ == "__main__":
    TrigerRAM().run()
