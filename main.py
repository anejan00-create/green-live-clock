

import os
from datetime import datetime

from kivy.app import App
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.anchorlayout import AnchorLayout
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.image import Image
from kivy.uix.label import Label
from kivy.uix.widget import Widget

import jdatetime
from hijridate import Gregorian
import arabic_reshaper
from bidi.algorithm import get_display


# ---------- تنظیمات ----------

Window.clearcolor = (0.025, 0.12, 0.09, 1)

BACKGROUND = "/storage/emulated/0/Pictures/green_background.png"

FONT_OPTIONS = [
    "/system/fonts/NotoNaskhArabic-Regular.ttf",
    "/system/fonts/NotoNaskhArabicUI-Regular.ttf"
]

FONT = next(
    (f for f in FONT_OPTIONS if os.path.exists(f)),
    None
)


# ---------- فارسی‌سازی نوشته‌ها ----------

def fa(text):
    text = str(text)

    english_digits = "0123456789"
    persian_digits = "۰۱۲۳۴۵۶۷۸۹"

    for a, b in zip(english_digits, persian_digits):
        text = text.replace(a, b)

    return get_display(
        arabic_reshaper.reshape(text)
    )


# ---------- برنامه ساعت ----------

class GreenClock(App):

    def build(self):

        # صفحه اصلی
        root = FloatLayout()

        # تصویر پس‌زمینه
        background = Image(
            source=BACKGROUND,
            allow_stretch=True,
            keep_ratio=False,
            size_hint=(1, 1),
            pos_hint={"x": 0, "y": 0}
        )

        root.add_widget(background)

        # محل قرارگیری ساعت و تاریخ
        content = AnchorLayout(
            anchor_x="center",
            anchor_y="center"
        )

        # چیدمان عمودی
        layout = BoxLayout(
            orientation="vertical",
            size_hint=(1, None),
            height=430,
            padding=(20, 10),
            spacing=0
        )

        # روز هفته           
        self.week = Label(
            text="",
            font_size="27sp",
            color=(1, 0.85, 0.45, 1),
            font_name=FONT,
            size_hint_y=None,
            height=45,
            pos_hint={"top": 1}
        )

        layout.add_widget(self.week)

        layout.add_widget(
            Widget(size_hint_y=None, height=114)
        )
        # ساعت
        self.clock = Label(
            text="",
            font_size="85sp",
            color=(0.35, 1, 0.55, 1),
            font_name=FONT
        )

        layout.add_widget(self.clock)

        layout.add_widget(
            Widget(size_hint_y=None, height=38)
        )

        # تاریخ شمسی
        self.shamsi = Label(
            text="",
            font_size="25sp",
            color=(1, 0.85, 0.45, 1),
            font_name=FONT
        )

        layout.add_widget(self.shamsi)

        layout.add_widget(
            Widget(size_hint_y=None, height=35)
        )

        # تاریخ قمری
        self.ghamari = Label(
            text="",
            font_size="21sp",
            color=(0.85, 1, 0.85, 1),
            font_name=FONT
        )

        layout.add_widget(self.ghamari)

        # قرار دادن ساعت روی تصویر
        content.add_widget(layout)
        root.add_widget(content)

        # به‌روزرسانی هر ثانیه
        Clock.schedule_interval(
            self.update_clock, 1
        )

        self.update_clock(0)

        return root

    # ---------- به‌روزرسانی ساعت و تاریخ ----------

    def update_clock(self, dt):

        now = datetime.now()

        weekdays = [
            "دوشنبه",
            "سه‌شنبه",
            "چهارشنبه",
            "پنجشنبه",
            "جمعه",
            "شنبه",
            "یکشنبه"
        ]

        shamsi_months = [
            "فروردین",
            "اردیبهشت",
            "خرداد",
            "تیر",
            "مرداد",
            "شهریور",
            "مهر",
            "آبان",
            "آذر",
            "دی",
            "بهمن",
            "اسفند"
        ]

        hijri_months = [
            "محرم",
            "صفر",
            "ربیع الاول",
            "ربیع الثانی",
            "جمادی الاول",
            "جمادی الثانی",
            "رجب",
            "شعبان",
            "رمضان",
            "شوال",
            "ذی القعده",
            "ذی الحجه"
        ]

        # ساعت
        self.clock.text = fa(
            now.strftime("%H:%M:%S")
        )

        # روز هفته
        self.week.text = fa(
            weekdays[now.weekday()]
        )

        # تاریخ شمسی
        sh = jdatetime.date.fromgregorian(
            date=now.date()
        )

        shamsi_text = (
            f"{sh.day} "
            f"{shamsi_months[sh.month - 1]} "
            f"{sh.year}"
        )

        self.shamsi.text = fa(shamsi_text)

        # تاریخ قمری
        lunar = Gregorian(
            now.year,
            now.month,
            now.day
        ).to_hijri()

        lunar_text = (
            f"{lunar.day} "
            f"{hijri_months[lunar.month - 1]} "
            f"{lunar.year}"
        )

        self.ghamari.text = fa(lunar_text)


# ---------- اجرای برنامه ----------

if __name__ == "__main__":
    GreenClock().run()
