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


Window.size = (1100, 800)
Window.clearcolor = (0.035, 0.045, 0.105, 1)

BG = (0.035, 0.045, 0.105, 1)
CARD = (0.075, 0.085, 0.17, 1)
PINK = (0.95, 0.20, 0.55, 1)
PURPLE = (0.48, 0.25, 0.85, 1)
WHITE = (1, 1, 1, 1)
MUTED = (0.65, 0.68, 0.78, 1)
GREEN = (0.15, 0.85, 0.55, 1)

FLAMES_DATA = {
    "F": ("Friends 🤝", "Bond Strength"),
    "L": ("Love ❤️", "Compatibility Score"),
    "A": ("Affection 😊", "Crush Intensity"),
    "M": ("Marriage 💍", "Marital Bliss"),
    "E": ("Enemies 😈", "Rivalry Quotient"),
    "S": ("Siblings 🏠", "Nuisance Factor")
}


def calculate_flames(name1, name2):

    first = list(name1.replace(" ", "").lower())
    second = list(name2.replace(" ", "").lower())

    total = len(first) + len(second)

    for char in first[:]:
        if char in second:
            first.remove(char)
            second.remove(char)

    remaining = len(first) + len(second)
    matched = total - remaining

    if remaining == 0:
        return None, 0, remaining

    flames = ["F", "L", "A", "M", "E", "S"]
    index = 0

    while len(flames) > 1:
        index = (index + remaining - 1) % len(flames)
        flames.pop(index)

    result = flames[0]
    score = 30 + round((matched / total) * 70)

    return result, score, remaining


class Card(BoxLayout):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.orientation = "vertical"
        self.padding = dp(15)
        self.spacing = dp(10)
        self.size_hint_y = None

        with self.canvas.before:
            Color(*CARD)
            self.rect = RoundedRectangle(
                pos=self.pos,
                size=self.size,
                radius=[dp(18)]
            )

        self.bind(pos=self.update_rect, size=self.update_rect)

    def update_rect(self, *args):
        self.rect.pos = self.pos
        self.rect.size = self.size


class FlamesGame(App):

    def build(self):

        self.rounds = 0
        self.total_score = 0
        self.results = {key: 0 for key in FLAMES_DATA}

        root = BoxLayout(
            orientation="vertical",
            padding=dp(20),
            spacing=dp(15)
        )

        scroll = ScrollView(do_scroll_x=False)

        self.main = BoxLayout(
            orientation="vertical",
            spacing=dp(18),
            size_hint_y=None
        )
        self.main.bind(minimum_height=self.main.setter("height"))

        scroll.add_widget(self.main)
        root.add_widget(scroll)

        self.create_header()
        self.create_game_panel()
        self.create_statistics()

        return root

    def create_header(self):

        header = BoxLayout(
            orientation="vertical",
            size_hint_y=None,
            height=dp(80)
        )

        header.add_widget(Label(
            text="[b]💗 FLAMES GAME[/b]",
            markup=True,
            font_size=sp(30),
            color=PINK
        ))

        header.add_widget(Label(
            text="Discover Your Relationship Connection ✨",
            font_size=sp(14),
            color=MUTED
        ))

        self.main.add_widget(header)

    def create_game_panel(self):

        content = BoxLayout(
            orientation="horizontal",
            spacing=dp(15),
            size_hint_y=None,
            height=dp(440)
        )

        left = Card(size_hint_x=0.5)

        left.add_widget(Label(
            text="[b]Enter Your Names[/b]",
            markup=True,
            color=WHITE,
            font_size=sp(21),
            size_hint_y=None,
            height=dp(40)
        ))

        left.add_widget(Label(
            text="First Name",
            color=MUTED,
            size_hint_y=None,
            height=dp(25)
        ))

        self.name1 = TextInput(
            hint_text="Enter first name",
            multiline=False,
            size_hint_y=None,
            height=dp(45),
            background_color=(0.12, 0.13, 0.23, 1),
            foreground_color=WHITE,
            cursor_color=PINK,
            padding=dp(12)
        )
        left.add_widget(self.name1)

        left.add_widget(Label(
            text="Second Name",
            color=MUTED,
            size_hint_y=None,
            height=dp(25)
        ))

        self.name2 = TextInput(
            hint_text="Enter second name",
            multiline=False,
            size_hint_y=None,
            height=dp(45),
            background_color=(0.12, 0.13, 0.23, 1),
            foreground_color=WHITE,
            cursor_color=PINK,
            padding=dp(12)
        )
        left.add_widget(self.name2)

        left.add_widget(Label(
            text="[b]FLAMES Categories[/b]",
            markup=True,
            color=WHITE,
            size_hint_y=None,
            height=dp(35)
        ))

        options = GridLayout(
            cols=2,
            spacing=dp(8),
            size_hint_y=None,
            height=dp(120)
        )

        for key, (title, desc) in FLAMES_DATA.items():
            options.add_widget(Label(
                text=f"[b]{title}[/b]\n[size=11]{desc}[/size]",
                markup=True,
                color=WHITE,
                font_size=sp(14),
                halign="center"
            ))

        left.add_widget(options)

        find_button = Button(
            text="💖  Find My Result",
            size_hint_y=None,
            height=dp(48),
            background_normal="",
            background_color=PINK,
            color=WHITE,
            font_size=sp(17),
            bold=True
        )
        find_button.bind(on_press=self.find_result)
        left.add_widget(find_button)

        right = Card(size_hint_x=0.5)

        right.add_widget(Label(
            text="[b]✨ MATCH REPORT CARD[/b]",
            markup=True,
            color=PINK,
            font_size=sp(20),
            size_hint_y=None,
            height=dp(45)
        ))

        self.result_label = Label(
            text="💗\n\nYour Result Will Appear Here!\n\nEnter Two Names",
            color=WHITE,
            font_size=sp(19),
            halign="center"
        )
        right.add_widget(self.result_label)

        self.score_label = Label(
            text="Compatibility Score: --",
            color=GREEN,
            font_size=sp(18),
            size_hint_y=None,
            height=dp(40)
        )
        right.add_widget(self.score_label)

        self.details_label = Label(
            text="Your FLAMES journey starts here ✨",
            color=MUTED,
            size_hint_y=None,
            height=dp(40)
        )
        right.add_widget(self.details_label)

        reset_button = Button(
            text="🔄  Play Again",
            size_hint_y=None,
            height=dp(45),
            background_normal="",
            background_color=PURPLE,
            color=WHITE
        )
        reset_button.bind(on_press=self.reset_game)
        right.add_widget(reset_button)

        content.add_widget(left)
        content.add_widget(right)

        self.main.add_widget(content)

    def find_result(self, instance):

        first = self.name1.text.strip()
        second = self.name2.text.strip()

        if not first or not second:
            self.result_label.text = "⚠️\n\nPlease Enter Both Names!"
            return

        if not first.replace(" ", "").isalpha() or not second.replace(" ", "").isalpha():
            self.result_label.text = "⚠️\n\nEnter Valid Alphabetic Names!"
            return

        result, score, remaining = calculate_flames(first, second)

        if result is None:
            self.result_label.text = (
                "✨\n\nNo Remaining Letters!\n"
                "FLAMES Result Cannot Be Calculated."
            )
            self.score_label.text = "Compatibility Score: --"
            return

        title, description = FLAMES_DATA[result]

        self.rounds += 1
        self.total_score += score
        self.results[result] += 1

        self.result_label.text = (
            f"💞\n\n[b]{first.title()} + {second.title()}[/b]\n\n"
            f"[color=ff4d9d][b]{title}[/b][/color]\n\n"
            f"{description}"
        )
        self.result_label.markup = True

        self.score_label.text = f"💖 Compatibility Score: {score}%"

        self.details_label.text = (
            f"Remaining Letters: {remaining}\n"
            f"Total Rounds: {self.rounds}"
        )

        self.update_statistics()

    def create_statistics(self):

        self.stats_card = Card()

        self.stats_card.add_widget(Label(
            text="[b]📊 SESSION STATISTICS[/b]",
            markup=True,
            color=PINK,
            font_size=sp(21),
            size_hint_y=None,
            height=dp(40)
        ))

        self.stats_label = Label(
            text="Rounds Played: 0\n"
                 "Average Score: 0%\n"
                 "Most Common Result: --",
            color=WHITE,
            font_size=sp(16),
            size_hint_y=None,
            height=dp(100)
        )

        self.stats_card.add_widget(self.stats_label)
        self.main.add_widget(self.stats_card)

    def update_statistics(self):

        average = round(self.total_score / self.rounds)

        most_common = max(self.results, key=self.results.get)

        common_text = (
            FLAMES_DATA[most_common][0]
            if self.results[most_common] > 0 else "--"
        )

        self.stats_label.text = (
            f"Rounds Played: {self.rounds}\n"
            f"Average Score: {average}%\n"
            f"Most Common Result: {common_text}"
        )

    def reset_game(self, instance):

        self.name1.text = ""
        self.name2.text = ""

        self.result_label.text = (
            "💗\n\nYour Result Will Appear Here!\n\nEnter Two Names"
        )

        self.score_label.text = "Compatibility Score: --"

        self.details_label.text = (
            "Your FLAMES journey starts here ✨"
        )


if __name__ == "__main__":
    FlamesGame().run()
