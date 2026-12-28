from kivy.app import App
from kivy.core.window import Window
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from kivy.uix.button import Button
from kivy.graphics import Color, RoundedRectangle
from kivy.metrics import dp


Window.size = (1400, 900)
Window.clearcolor = (0.055, 0.075, 0.12, 1)


# Weekly timetable
TIMETABLE = {
    "MON": [
        "BCAI", "RES", "BREAK", "BDA",
        "SPORTS", "LUNCH", "CC", "FSD AI"
    ],
    "TUE": [
        "BDA & CC LAB", "BDA & CC LAB", "BREAK",
        "BDA & CC LAB", "QTA", "LUNCH", "BDA", "BCAI"
    ],
    "WED": [
        "FSD AI LAB", "FSD AI LAB", "BREAK",
        "FSD AI LAB", "CC", "LUNCH", "IPR", "RES"
    ],
    "THU": [
        "IPR", "BDA", "BREAK", "FSD AI",
        "BCAI", "LUNCH", "FSD AI", "RES"
    ],
    "FRI": [
        "CC", "TUTORIAL", "BREAK", "FSD AI",
        "BCAI", "LUNCH", "FSD AI", "CC"
    ],
    "SAT": [
        "RES", "BDA", "BREAK", "FSD AI",
        "RES", "LUNCH", "BCAI", "FSD AI"
    ]
}

TIMINGS = [
    "DAY",
    "09:00 AM\n10:00 AM",
    "10:00 AM\n11:00 AM",
    "11:00 AM\n11:10 AM",
    "11:10 AM\n12:10 PM",
    "12:10 PM\n01:10 PM",
    "01:10 PM\n02:00 PM",
    "02:00 PM\n03:00 PM",
    "03:00 PM\n04:00 PM"
]

SUBJECTS = {
    "BCAI": "Cloud Computing For AI",
    "BDA": "Big Data Analytics & AI Applications",
    "FSD AI": "Full Stack AI Development",
    "IPR": "Technical Paper Writing & IPR",
    "QTA": "Quantum Computing and Artificial Intelligence",
    "RES": "Renewable Energy Sources",
    "CC": "CC (as shown in college timetable)",
    "SPORTS": "Sports",
    "TUTORIAL": "Tutorial",
    "BDA & CC LAB": "Big Data & Cloud Computing Lab",
    "FSD AI LAB": "Full Stack AI Lab",
    "LUNCH": "Lunch Break",
    "BREAK": "Short Break"
}

FACULTY = [
    ("Cloud Computing For AI", "Mrs. P. Swathi"),
    ("Big Data Analytics & AI Applications", "Dr. P. Vara Prasad"),
    ("Full Stack AI Development", "Mr. S. Siva Ramaiah"),
    ("Block Chain For AI", "Dr. G. Rama Subba Reddy"),
    ("Quantum Computing and Artificial Intelligence", "Mrs. P. Swathi"),
    ("Renewable Energy Sources", "Mr. Nanda Kishore"),
    ("Big Data & Cloud Computing Lab",
     "Dr. P. Vara Prasad / Mrs. P. Swathi Reddy"),
    ("Full Stack AI Lab",
     "Mr. S. Siva Ramaiah / Ms. Sameera Bhanu"),
    ("Soft Skills Lab", "Dr. D. Siva Prasad"),
    ("Technical Paper Writing & IPR", "Mr. S. Naresh Kumar")
]


COLORS = {
    "BCAI": (0.16, 0.42, 0.75, 1),
    "BDA": (0.12, 0.55, 0.48, 1),
    "FSD AI": (0.48, 0.30, 0.75, 1),
    "IPR": (0.72, 0.38, 0.18, 1),
    "QTA": (0.18, 0.48, 0.68, 1),
    "RES": (0.28, 0.52, 0.30, 1),
    "CC": (0.60, 0.38, 0.22, 1),
    "SPORTS": (0.68, 0.30, 0.38, 1),
    "TUTORIAL": (0.40, 0.43, 0.52, 1),
    "BDA & CC LAB": (0.10, 0.40, 0.45, 1),
    "FSD AI LAB": (0.42, 0.28, 0.67, 1),
    "BREAK": (0.25, 0.29, 0.36, 1),
    "LUNCH": (0.25, 0.29, 0.36, 1)
}


class TimetableCell(BoxLayout):

    def __init__(self, text, color, **kwargs):
        super().__init__(
            orientation="vertical",
            padding=dp(5),
            spacing=dp(3),
            **kwargs
        )

        self.size_hint_y = None
        self.height = dp(75)

        with self.canvas.before:
            Color(*color)
            self.bg = RoundedRectangle(
                pos=self.pos,
                size=self.size,
                radius=[dp(8)]
            )

        self.bind(pos=self.update_bg, size=self.update_bg)

        label = Label(
            text=text,
            color=(1, 1, 1, 1),
            font_size=dp(12),
            bold=True,
            halign="center",
            valign="middle"
        )
        label.bind(
            size=lambda instance, value:
            setattr(instance, "text_size", value)
        )
        self.add_widget(label)

    def update_bg(self, *args):
        self.bg.pos = self.pos
        self.bg.size = self.size


class TimetableApp(App):

    def build(self):

        root = BoxLayout(
            orientation="vertical",
            padding=dp(15),
            spacing=dp(12)
        )

        # Main heading
        heading = Label(
            text="[b]STUDENT TIMETABLE MANAGEMENT SYSTEM[/b]",
            markup=True,
            font_size=dp(26),
            color=(0.35, 0.75, 1, 1),
            size_hint_y=None,
            height=dp(45)
        )
        root.add_widget(heading)

        college = Label(
            text=(
                "SAI RAJESWARI INSTITUTE OF TECHNOLOGY "
                "(AUTONOMOUS)\n"
                "III-II CSE (AI & ML) | A.Y. 2026-2027"
            ),
            font_size=dp(15),
            bold=True,
            color=(0.9, 0.92, 1, 1),
            size_hint_y=None,
            height=dp(55)
        )
        root.add_widget(college)

        # Horizontal and vertical scrolling
        scroll = ScrollView(
            do_scroll_x=True,
            do_scroll_y=True,
            bar_width=dp(8)
        )

        table = GridLayout(
            cols=9,
            spacing=dp(5),
            padding=dp(5),
            size_hint=(None, None),
            row_default_height=dp(75),
            row_force_default=True
        )

        table.bind(minimum_height=table.setter("height"))
        table.width = dp(1160)

        # Table headings
        for i, heading_text in enumerate(TIMINGS):

            if i == 0:
                color = (0.12, 0.22, 0.38, 1)
            elif i in (3, 6):
                color = (0.35, 0.25, 0.15, 1)
            else:
                color = (0.12, 0.28, 0.46, 1)

            table.add_widget(
                TimetableCell(
                    heading_text,
                    color,
                    size_hint_x=None,
                    width=dp(125)
                )
            )

        # Timetable rows
        for day, subjects in TIMETABLE.items():

            table.add_widget(
                TimetableCell(
                    day,
                    (0.12, 0.22, 0.38, 1),
                    size_hint_x=None,
                    width=dp(125)
                )
            )

            for subject in subjects:

                table.add_widget(
                    TimetableCell(
                        subject,
                        COLORS.get(
                            subject,
                            (0.2, 0.3, 0.4, 1)
                        ),
                        size_hint_x=None,
                        width=dp(125)
                    )
                )

        scroll.add_widget(table)
        root.add_widget(scroll)

        # Subject details heading
        details_heading = Label(
            text="[b]SUBJECT & FACULTY DETAILS[/b]",
            markup=True,
            font_size=dp(19),
            color=(0.35, 0.75, 1, 1),
            size_hint_y=None,
            height=dp(35)
        )
        root.add_widget(details_heading)

        details_scroll = ScrollView(
            size_hint_y=0.38,
            bar_width=dp(7)
        )

        details = GridLayout(
            cols=2,
            spacing=dp(5),
            padding=dp(5),
            size_hint_y=None
        )
        details.bind(minimum_height=details.setter("height"))

        for title in ["SUBJECT NAME", "FACULTY NAME"]:
            details.add_widget(
                Button(
                    text=title,
                    bold=True,
                    background_normal="",
                    background_color=(0.12, 0.28, 0.46, 1),
                    size_hint_y=None,
                    height=dp(40)
                )
            )

        for subject, faculty in FACULTY:

            for value in [subject, faculty]:
                details.add_widget(
                    Label(
                        text=value,
                        color=(0.92, 0.94, 1, 1),
                        font_size=dp(12),
                        size_hint_y=None,
                        height=dp(45),
                        halign="center",
                        valign="middle"
                    )
                )

        details_scroll.add_widget(details)
        root.add_widget(details_scroll)

        footer = Label(
            text="MONDAY - SATURDAY | CLASS TIMINGS: 09:00 AM - 04:00 PM",
            font_size=dp(12),
            color=(0.5, 0.75, 0.9, 1),
            size_hint_y=None,
            height=dp(30)
        )
        root.add_widget(footer)

        return root


if __name__ == "__main__":
    TimetableApp().run()
