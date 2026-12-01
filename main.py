import uuid
import re
from datetime import datetime

from kivy.app import App
from kivy.core.window import Window
from kivy.metrics import dp, sp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.widget import Widget
from kivy.uix.textinput import TextInput
from kivy.uix.popup import Popup
from kivy.storage.jsonstore import JsonStore
from kivy.graphics import Color, RoundedRectangle, Ellipse
from kivy.utils import get_color_from_hex


# -----------------------------------------
# TRIGER RAM - STAGE 1
# Single-file version: interface + offline profile + local TR ID
# -----------------------------------------

BG = get_color_from_hex("#080B12")
CARD = get_color_from_hex("#111827")
CARD2 = get_color_from_hex("#182235")
BLUE = get_color_from_hex("#2589FF")
WHITE = get_color_from_hex("#F3F6FC")
GRAY = get_color_from_hex("#8995A8")
GREEN = get_color_from_hex("#25D695")
RED = get_color_from_hex("#FF647C")

Window.clearcolor = BG


def make_label(text, size=15, color=WHITE, bold=False, halign="left"):
    return Label(
        text=text,
        font_size=sp(size),
        color=color,
        bold=bold,
        halign=halign,
        valign="middle",
        size_hint_y=None,
        height=dp(30)
    )


class Panel(BoxLayout):
    def __init__(self, bg=CARD, radius=18, **kwargs):
        super().__init__(**kwargs)
        with self.canvas.before:
            Color(*bg)
            self.rect = RoundedRectangle(
                pos=self.pos,
                size=self.size,
                radius=[dp(radius)]
            )
        self.bind(pos=self.update_rect, size=self.update_rect)

    def update_rect(self, *args):
        self.rect.pos = self.pos
        self.rect.size = self.size


class Dot(Widget):
    def __init__(self, color=GREEN, **kwargs):
        super().__init__(**kwargs)
        with self.canvas:
            Color(*color)
            self.circle = Ellipse(pos=self.pos, size=(dp(9), dp(9)))
        self.bind(pos=self.update_dot, size=self.update_dot)

    def update_dot(self, *args):
        self.circle.pos = self.pos
        self.circle.size = (dp(9), dp(9))


class TRButton(Button):
    def __init__(self, text, bg=BLUE, **kwargs):
        super().__init__(
            text=text,
            font_size=sp(14),
            bold=True,
            color=WHITE,
            background_normal="",
            background_down="",
            background_color=(0, 0, 0, 0),
            size_hint_y=None,
            height=dp(48),
            **kwargs
        )
        with self.canvas.before:
            Color(*bg)
            self.rect = RoundedRectangle(
                pos=self.pos,
                size=self.size,
                radius=[dp(14)]
            )
        self.bind(pos=self.update_rect, size=self.update_rect)

    def update_rect(self, *args):
        self.rect.pos = self.pos
        self.rect.size = self.size


class NavButton(Button):
    def __init__(self, text, **kwargs):
        super().__init__(
            text=text,
            font_size=sp(11),
            color=GRAY,
            background_normal="",
            background_down="",
            background_color=(0, 0, 0, 0),
            **kwargs
        )


class TrigerRAM(App):
    def build(self):
        self.title = "TRIGER RAM"

        # Ҳамаи маълумоти профил дар телефони худ нигоҳ дошта мешавад.
        self.store = JsonStore(self.user_data_dir + "/triger_profile.json")
        self.profile = self.load_or_create_profile()

        self.current_page = "Чатҳо"

        root = BoxLayout(
            orientation="vertical",
            padding=[dp(14), dp(10), dp(14), dp(8)],
            spacing=dp(8)
        )

        # HEADER
        self.header = BoxLayout(
            orientation="horizontal",
            size_hint_y=None,
            height=dp(58),
            spacing=dp(8)
        )

        brand = BoxLayout(orientation="vertical", spacing=0)
        brand.add_widget(Label(
            text="[b]TRIGER[/b] [color=2589FF]RAM[/color]",
            markup=True,
            font_size=sp(22),
            color=WHITE,
            halign="left",
            valign="middle"
        ))
        brand.add_widget(Label(
            text="OFFLINE MESSENGER",
            font_size=sp(9),
            color=GRAY,
            halign="left",
            valign="middle"
        ))

        self.header.add_widget(brand)
        self.header.add_widget(Widget())

        self.connection_label = Label(
            text="● OFFLINE",
            font_size=sp(11),
            color=GREEN,
            size_hint_x=None,
            width=dp(90)
        )
        self.header.add_widget(self.connection_label)
        root.add_widget(self.header)

        # MAIN CONTENT
        self.content = BoxLayout(orientation="vertical")
        root.add_widget(self.content)

        # BOTTOM NAVIGATION
        self.nav = BoxLayout(
            size_hint_y=None,
            height=dp(58),
            spacing=dp(4)
        )

        self.nav_items = ["Чатҳо", "Наздик", "Файлҳо", "Профил"]
        self.nav_buttons = {}

        for item in self.nav_items:
            btn = NavButton(text=item)
            btn.bind(
                on_release=lambda instance, page=item: self.show_page(page)
            )
            self.nav_buttons[item] = btn
            self.nav.add_widget(btn)

        root.add_widget(self.nav)
        self.show_page("Чатҳо")
        return root

    # ---------------- PROFILE / OFFLINE ID ----------------

    def load_or_create_profile(self):
        if self.store.exists("profile"):
            data = self.store.get("profile")
            profile = {
                "tr_id": data.get("tr_id") or self.create_tr_id(),
                "internal_id": data.get("internal_id") or str(uuid.uuid4()),
                "name": data.get("name", "Корбари TRIGER RAM"),
                "birthday": data.get("birthday", ""),
                "created_at": data.get(
                    "created_at",
                    datetime.now().isoformat(timespec="seconds")
                ),
                "sync_status": data.get("sync_status", "offline")
            }
        else:
            profile = {
                "tr_id": self.create_tr_id(),
                "internal_id": str(uuid.uuid4()),
                "name": "Корбари TRIGER RAM",
                "birthday": "",
                "created_at": datetime.now().isoformat(timespec="seconds"),
                "sync_status": "offline"
            }

        self.store.put("profile", **profile)
        return profile

    @staticmethod
    def create_tr_id():
        # ID дар ин марҳила офлайн сохта мешавад.
        # То пайдо шудани сервер, ягонагии ҷаҳонии рақам кафолат дода намешавад.
        return "TR-" + uuid.uuid4().hex[:8].upper()

    def save_profile(self):
        self.store.put("profile", **self.profile)

    @staticmethod
    def valid_birthday(value):
        if not value.strip():
            return True
        if not re.fullmatch(r"\d{2}\.\d{2}\.\d{4}", value.strip()):
            return False
        try:
            date_value = datetime.strptime(value.strip(), "%d.%m.%Y").date()
            return date_value <= datetime.now().date()
        except ValueError:
            return False

    def edit_profile(self, instance=None):
        form = BoxLayout(
            orientation="vertical",
            spacing=dp(10),
            padding=dp(14)
        )

        name_input = TextInput(
            text=self.profile.get("name", ""),
            hint_text="Номи корбар",
            multiline=False,
            size_hint_y=None,
            height=dp(44),
            font_size=sp(14)
        )
        birthday_input = TextInput(
            text=self.profile.get("birthday", ""),
            hint_text="Рӯзи таваллуд: РР.ММ.СССС",
            multiline=False,
            size_hint_y=None,
            height=dp(44),
            font_size=sp(14)
        )

        form.add_widget(make_label("Ном", 12, GRAY))
        form.add_widget(name_input)
        form.add_widget(make_label("Рӯзи таваллуд", 12, GRAY))
        form.add_widget(birthday_input)

        message = make_label("", 11, RED)
        form.add_widget(message)

        buttons = BoxLayout(
            size_hint_y=None,
            height=dp(46),
            spacing=dp(8)
        )
        save_btn = TRButton("Захира кардан")
        cancel_btn = TRButton("Бекор", bg=CARD2)
        buttons.add_widget(save_btn)
        buttons.add_widget(cancel_btn)
        form.add_widget(buttons)

        popup = Popup(
            title="Таҳрири профил",
            content=form,
            size_hint=(0.92, None),
            height=dp(340),
            auto_dismiss=False
        )

        def save_changes(*args):
            name = name_input.text.strip()
            birthday = birthday_input.text.strip()

            if not name:
                message.text = "Номро ворид кун."
                return
            if not self.valid_birthday(birthday):
                message.text = "Сана нодуруст аст. Намуна: 27.04.2009"
                return

            self.profile["name"] = name
            self.profile["birthday"] = birthday
            self.save_profile()
            popup.dismiss()
            self.show_page("Профил")

        save_btn.bind(on_release=save_changes)
        cancel_btn.bind(on_release=lambda *args: popup.dismiss())
        popup.open()

    # ---------------- PAGE NAVIGATION ----------------

    def show_page(self, page):
        self.current_page = page
        self.content.clear_widgets()

        for name, btn in self.nav_buttons.items():
            btn.color = BLUE if name == page else GRAY

        if page == "Чатҳо":
            self.chat_page()
        elif page == "Наздик":
            self.nearby_page()
        elif page == "Файлҳо":
            self.files_page()
        elif page == "Профил":
            self.profile_page()

    # ---------------- CHATS ----------------

    def chat_page(self):
        layout = BoxLayout(
            orientation="vertical",
            spacing=dp(12)
        )

        layout.add_widget(make_label("Паёмҳо", 23, WHITE, True))
        layout.add_widget(make_label(
            "Муоширати маҳаллӣ бе интернет", 12, GRAY
        ))

        search = Panel(
            orientation="horizontal",
            padding=dp(12),
            size_hint_y=None,
            height=dp(48)
        )
        search.add_widget(make_label("⌕   Ҷустуҷӯи чат...", 13, GRAY))
        layout.add_widget(search)

        chats = [
            ("M", "Муҳаммад", "Салом! Чӣ хабар?", "Ҳоло"),
            ("A", "Дӯст", "Файл фиристода шуд", "10:35"),
            ("T", "Гурӯҳи мо", "Паёми нав", "Дирӯз")
        ]

        for avatar, name, message, time_text in chats:
            row = Panel(
                orientation="horizontal",
                padding=[dp(12), dp(7)],
                spacing=dp(10),
                size_hint_y=None,
                height=dp(76)
            )

            avatar_box = Panel(
                bg=CARD2,
                size_hint=(None, None),
                size=(dp(48), dp(48)),
                radius=24
            )
            avatar_box.add_widget(Label(
                text=avatar,
                font_size=sp(20),
                bold=True,
                color=BLUE
            ))
            row.add_widget(avatar_box)

            info = BoxLayout(orientation="vertical", spacing=dp(1))
            info.add_widget(make_label(name, 15, WHITE, True))
            info.add_widget(make_label(message, 12, GRAY))
            row.add_widget(info)

            row.add_widget(Label(
                text=time_text,
                font_size=sp(10),
                color=GRAY,
                size_hint_x=None,
                width=dp(45)
            ))
            layout.add_widget(row)

        layout.add_widget(Widget())
        new_chat = TRButton("+   Чати нав", bg=BLUE)
        new_chat.bind(on_release=self.not_ready_yet)
        layout.add_widget(new_chat)

        self.content.add_widget(layout)

    # ---------------- NEARBY DEVICES ----------------

    def nearby_page(self):
        layout = BoxLayout(
            orientation="vertical",
            spacing=dp(12)
        )

        layout.add_widget(make_label("Дастгоҳҳои наздик", 23, WHITE, True))
        layout.add_widget(make_label(
            "Пайвастшавӣ бе интернет", 12, GRAY
        ))

        wifi = Panel(
            orientation="vertical",
            padding=dp(15),
            spacing=dp(5),
            size_hint_y=None,
            height=dp(100)
        )
        wifi.add_widget(make_label("Wi-Fi Direct", 16, WHITE, True))
        wifi.add_widget(make_label(
            "Барои пайвасти мустақим байни телефонҳо", 11, GRAY
        ))
        layout.add_widget(wifi)

        bluetooth = Panel(
            orientation="vertical",
            padding=dp(15),
            spacing=dp(5),
            size_hint_y=None,
            height=dp(100)
        )
        bluetooth.add_widget(make_label("Bluetooth", 16, WHITE, True))
        bluetooth.add_widget(make_label(
            "Барои пайдо кардани дастгоҳҳои наздик", 11, GRAY
        ))
        layout.add_widget(bluetooth)

        self.scan_status = make_label(
            "Модули Android ҳанӯз пайваст нашудааст.", 12, GRAY
        )
        layout.add_widget(self.scan_status)

        scan_btn = TRButton("⌕   Ҷустуҷӯи дастгоҳҳо")
        scan_btn.bind(on_release=self.scan_devices)
        layout.add_widget(scan_btn)

        note = Panel(
            orientation="vertical",
            padding=dp(12),
            size_hint_y=None,
            height=dp(85)
        )
        note.add_widget(make_label("Маълумот", 13, BLUE, True))
        note.add_widget(make_label(
            "Wi-Fi Direct ва Bluetooth дар марҳилаи баъдӣ бо Android API фаъол мешаванд.",
            11, GRAY
        ))
        layout.add_widget(note)
        layout.add_widget(Widget())

        self.content.add_widget(layout)

    def scan_devices(self, instance):
        self.scan_status.text = (
            "Ҷустуҷӯи воқеӣ ҳоло фаъол нест — Android API лозим аст."
        )

    # ---------------- FILES ----------------

    def files_page(self):
        layout = BoxLayout(
            orientation="vertical",
            spacing=dp(12)
        )

        layout.add_widget(make_label("Файлҳо", 23, WHITE, True))
        layout.add_widget(make_label(
            "Интиқоли файлҳо байни дастгоҳҳо", 12, GRAY
        ))

        for title, description in [
            ("Суратҳо", "Интиқоли аксҳо"),
            ("Видеоҳо", "Интиқоли видеоҳо"),
            ("Ҳуҷҷатҳо", "PDF ва дигар файлҳо")
        ]:
            card = Panel(
                orientation="vertical",
                padding=dp(14),
                spacing=dp(4),
                size_hint_y=None,
                height=dp(76)
            )
            card.add_widget(make_label(title, 15, WHITE, True))
            card.add_widget(make_label(description, 11, GRAY))
            layout.add_widget(card)

        layout.add_widget(Widget())
        self.content.add_widget(layout)

    # ---------------- PROFILE PAGE ----------------

    def profile_page(self):
        layout = BoxLayout(
            orientation="vertical",
            spacing=dp(10)
        )

        layout.add_widget(make_label("Профил", 23, WHITE, True))

        avatar = Panel(
            orientation="vertical",
            padding=dp(12),
            size_hint_y=None,
            height=dp(105)
        )
        avatar.add_widget(Label(
            text="TR",
            font_size=sp(32),
            bold=True,
            color=BLUE
        ))
        avatar.add_widget(make_label(
            self.profile.get("name", "Корбари TRIGER RAM"),
            14, WHITE, True, "center"
        ))
        layout.add_widget(avatar)

        details = Panel(
            orientation="vertical",
            padding=dp(12),
            spacing=dp(5),
            size_hint_y=None,
            height=dp(142)
        )
        details.add_widget(make_label(
            "TR ID: " + self.profile["tr_id"], 13, BLUE, True
        ))
        details.add_widget(make_label(
            "Рӯзи таваллуд: " +
            (self.profile.get("birthday") or "Нишон дода нашудааст"),
            12, WHITE
        ))
        details.add_widget(make_label(
            "Ҳолати ID: Офлайн", 11, GREEN
        ))
        layout.add_widget(details)

        edit_btn = TRButton("✎   Таҳрири профил")
        edit_btn.bind(on_release=self.edit_profile)
        layout.add_widget(edit_btn)

        info = Panel(
            orientation="vertical",
            padding=dp(12),
            spacing=dp(4),
            size_hint_y=None,
            height=dp(90)
        )
        info.add_widget(make_label("Дар бораи TRIGER RAM", 13, BLUE, True))
        info.add_widget(make_label(
            "Маълумоти профил дар ҳамин телефон нигоҳ дошта мешавад. "
            "Ҳамоҳангсозии ID бо сервер ҳоло илова нашудааст.",
            10, GRAY
        ))
        layout.add_widget(info)

        layout.add_widget(Widget())
        self.content.add_widget(layout)

    # ---------------- GENERAL MESSAGE ----------------

    def not_ready_yet(self, instance):
        popup = Popup(
            title="TRIGER RAM",
            content=Label(
                text="Ин имконият дар марҳилаи оянда илова мешавад.",
                color=WHITE
            ),
            size_hint=(0.85, None),
            height=dp(170)
        )
        popup.open()


if __name__ == "__main__":
    TrigerRAM().run()
