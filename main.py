# ЕЗСП 3.0 — Рождественский пост
# Flet 0.28+ · запуск: flet run ezsp.py
import asyncio
import datetime as dt

import flet as ft

PIN = "1628"

MONTHS = ["января", "февраля", "марта", "апреля", "мая", "июня",
          "июля", "августа", "сентября", "октября", "ноября", "декабря"]
WEEKDAYS = ["понедельник", "вторник", "среда", "четверг",
            "пятница", "суббота", "воскресенье"]

PALETTES = {
    False: {
        "bg": "#F3F1E8", "card": "#FFFFFF", "soft": "#F4F6EF",
        "ink": "#142A24", "sub": "#6F8077", "line": "#E3E7DE",
        "accent": "#1E7A4C", "accent_soft": "#E0F0E5",
        "fast": "#7A5A8F", "fast_soft": "#F0E9F5",
        "danger": "#B4483C",
        "hero": "#2E2440", "hero_ink": "#FFFFFF",
        "hero_muted": "#C6B287", "hero_pill": "#EFE3C9",
        "hero_pill_ink": "#2E2440", "hero_ghost": "#453B58",
    },
    True: {
        "bg": "#0C110F", "card": "#151D19", "soft": "#1B2520",
        "ink": "#E9F1EA", "sub": "#8FA49A", "line": "#26322C",
        "accent": "#57C98D", "accent_soft": "#153024",
        "fast": "#C9A7E8", "fast_soft": "#241B33",
        "danger": "#E57E70",
        "hero": "#1E1830", "hero_ink": "#F1EBF8",
        "hero_muted": "#B5A379", "hero_pill": "#E9DCC2",
        "hero_pill_ink": "#241C33", "hero_ghost": "#2D2542",
    },
}

SCHEDULE = [
    {"id": "breakfast", "title": "Завтрак", "icon": "☀️",
     "time": "08:00 – 12:30", "start": 480, "end": 750},
    {"id": "lunch", "title": "Домашний обед", "icon": "🍲",
     "time": "12:30 – 15:00", "start": 750, "end": 900},
    {"id": "school", "title": "Школьный обед", "icon": "🏫",
     "time": "15:00 – 16:00", "start": 900, "end": 960},
    {"id": "yarche", "title": "«Ярче»", "icon": "🛒",
     "time": "17:20 – 19:30", "start": 1040, "end": 1170},
    {"id": "dinner", "title": "Ужин", "icon": "🌙",
     "time": "19:30 – 22:00", "start": 1170, "end": 1320},
    {"id": "night", "title": "Ночной блок", "icon": "🥛",
     "time": "22:00 – 00:00", "start": 1320, "end": 1440},
]

CONTENT = {
    "ordinary": {
        "breakfast": [
            ("Основа", "омлет (можно с сосиской или мясом) + обычный творог или творожная масса."),
        ],
        "lunch": [
            ("Щит", "овощи или салат в начале еды."),
            ("Основная еда", "мамина еда — 1 тарелка без добавок + 1 кусок хлеба или 1 булочка."),
            ("Десерт №2", "строго 1 штука из вазочки: 1 конфета ИЛИ 1 печенье."),
        ],
        "school": [
            ("Если обедал дома", "булочка + сок."),
            ("Если не обедал", "порция + булочка + сок."),
        ],
        "yarche": [
            ("База", "1 позиция из спокойного списка: 100% сок 0,2 л, вода, банан, яблоко, зерновая булка или орешки."),
            ("Исключение", "в тяжёлый день — 1 батончик или сладость, чтобы снять стресс. Не как ежедневная привычка."),
        ],
        "dinner": [
            ("Щит", "салат или овощи."),
            ("Основная еда", "гарнир и мясо — 1 тарелка + максимум 1 кусок хлеба."),
            ("Десерт №3", "1 конфета + 1 печенье (редко — ещё 1 мини-сладость)."),
        ],
        "night": [
            ("Основа", "1 стакан кефира + 1–2 хлебца (или кусок хлеба)."),
            ("Клапан", "строго 1 мелкий пункт: 1 конфета, 1 печенье ИЛИ 1 ложка варенья к чаю. Сразу на блюдце, пачку убрать — кухня закрыта."),
        ],
    },
    "fast": {
        "breakfast": [
            ("Основа", "омлет — если готовишь сам, без мяса и сосисок; если сделали родные, ешь спокойно. Творог без сахара и варенья."),
            ("Десерт №1", "яблоко. На крайний случай — 1 конфета."),
        ],
        "lunch": [
            ("Щит", "овощи или салат."),
            ("Основная еда", "мамина еда с мясом + максимум 1 кусок хлеба."),
            ("Десерт №2", "0 — из вазочки ничего не берёшь."),
        ],
        "school": [
            ("Школа", "0 — в буфет не заходишь, только вода."),
        ],
        "yarche": [
            ("Идеал", "0 — проходишь мимо."),
            ("Крайний случай", "обычная или минеральная вода."),
        ],
        "dinner": [
            ("Щит", "салат или овощи перед едой."),
            ("Основная еда", "гарнир и мясо — 1 тарелка + максимум 1 кусок хлеба."),
            ("Десерт №3", "варенье 1–2 ч. л. + 2–3 мелких печенья на блюдце. Конфеты и шоколад под запретом."),
        ],
        "night": [
            ("Основа", "1 стакан кефира + 1–2 хлебца."),
            ("Клапан", "фабричные сладости ночью закрыты. Если накрывает голод — 1 фрукт (яблоко или банан) или 1 ч. л. варенья в чай."),
        ],
    },
}


def _mi(name):
    return getattr(ft.Icons, name, ft.Icons.CIRCLE_OUTLINED)


class EzspApp:
    def __init__(self, page: ft.Page):
        self.page = page
        self.dark = self._detect_dark()
        self.p = PALETTES[self.dark]

        self.pin = []
        self.pin_error = False
        self.unlocked = False

        self.day = dt.date.today()
        self.is_fast = self.day.weekday() in (2, 4)
        self.checked = set()
        self.follow = True

        start_idx = self._now_index()
        self.idx = start_idx if start_idx is not None else 0
        self.last_cur = None

        self.dots = []
        self.list_col = None
        self.nodes = {}
        self.heights = []
        self.bar_host = None
        self.bar_left = None
        self.bar_right = None
        self.bar_track = self.p["line"]

    # ---------- запуск ----------
    def start(self):
        self.page.padding = 0
        self.page.spacing = 0
        self.page.theme_mode = ft.ThemeMode.DARK if self.dark else ft.ThemeMode.LIGHT
        self.page.bgcolor = self.p["bg"]
        self.page.on_keyboard_event = self._on_key
        self._mount(self._lock_view())
        self.page.run_task(self._ticker)

    def _mount(self, view):
        self.page.controls.clear()
        self.page.add(ft.SafeArea(content=view, expand=True))
        self.page.update()

    def _detect_dark(self):
        try:
            return self.page.platform_brightness == ft.Brightness.DARK
        except Exception:
            return False

    # ---------- экран входа ----------
    def _key_btn(self, text, icon=None, handler=None):
        p = self.p
        if handler is None:
            handler = lambda e, d=text: self._digit(d)
        return ft.Container(
            width=66, height=66, border_radius=33, bgcolor=p["card"],
            alignment=ft.Alignment.CENTER, on_click=handler, ink=True,
            shadow=ft.BoxShadow(
                blur_radius=14,
                color=ft.Colors.with_opacity(0.32 if self.dark else 0.07, "#000000"),
                offset=ft.Offset(0, 4),
            ),
            content=(ft.Text(text, size=22, weight=ft.FontWeight.W_500, color=p["ink"])
                     if text is not None else ft.Icon(icon, size=22, color=p["sub"])),
        )

    def _lock_view(self):
        p = self.p
        self.pin = []
        self.pin_error = False
        self.dots = [
            ft.Container(width=11, height=11, border_radius=6,
                         border=ft.Border.all(width=1.3, color=p["line"]))
            for _ in range(4)
        ]

        rows = []
        for line in (["1", "2", "3"], ["4", "5", "6"], ["7", "8", "9"]):
            rows.append(ft.Row(
                [self._key_btn(k) for k in line],
                spacing=16, alignment=ft.MainAxisAlignment.CENTER,
            ))
        rows.append(ft.Row([
            ft.Container(width=66, height=66),
            self._key_btn("0"),
            self._key_btn(None, ft.Icons.BACKSPACE_OUTLINED, self._backspace),
        ], spacing=16, alignment=ft.MainAxisAlignment.CENTER))

        return ft.Container(
            expand=True, bgcolor=p["bg"], alignment=ft.Alignment.CENTER,
            content=ft.Column([
                ft.Container(width=64, height=64, border_radius=21,
                             bgcolor=p["accent_soft"], alignment=ft.Alignment.CENTER,
                             content=ft.Icon(_mi("SPA_OUTLINED"), size=26, color=p["accent"])),
                ft.Container(height=12),
                ft.Text("ЕЗСП 3.0", size=17, weight=ft.FontWeight.W_700, color=p["ink"]),
                ft.Container(height=2),
                ft.Text("Рождественский пост", size=10, color=p["sub"]),
                ft.Container(height=30),
                ft.Row(self.dots, spacing=14, alignment=ft.MainAxisAlignment.CENTER),
                ft.Container(height=26),
                ft.Column(rows, spacing=14, horizontal_alignment=ft.CrossAxisAlignment.CENTER),
            ], spacing=0, horizontal_alignment=ft.CrossAxisAlignment.CENTER, tight=True),
        )

    def _digit(self, d):
        if self.pin_error or len(self.pin) >= 4:
            return
        self.pin.append(d)
        self._paint_dots()
        if len(self.pin) == 4:
            if "".join(self.pin) == PIN:
                self.page.run_task(self._unlock)
            else:
                self.pin_error = True
                self._paint_dots()
                self.page.run_task(self._reset_pin)

    def _backspace(self, e=None):
        if self.pin_error:
            return
        if self.pin:
            self.pin.pop()
            self._paint_dots()

    def _paint_dots(self):
        p = self.p
        for i, dot in enumerate(self.dots):
            if self.pin_error:
                dot.bgcolor, dot.border = p["danger"], None
            elif i < len(self.pin):
                dot.bgcolor, dot.border = p["accent"], None
            else:
                dot.bgcolor, dot.border = "transparent", ft.Border.all(width=1.3, color=p["line"])
        try:
            self.page.update()
        except Exception:
            pass

    async def _unlock(self):
        await asyncio.sleep(0.12)
        self.unlocked = True
        self.pin = []
        self.day = dt.date.today()
        self.is_fast = self.day.weekday() in (2, 4)
        self.follow = True
        idx = self._now_index()
        self.idx = idx if idx is not None else 0
        self._rebuild_main()

    async def _reset_pin(self):
        await asyncio.sleep(0.45)
        self.pin = []
        self.pin_error = False
        self._paint_dots()

    def _on_key(self, e: ft.KeyboardEvent):
        if self.unlocked:
            return
        if e.key in "0123456789" and len(e.key) == 1:
            self._digit(e.key)
        elif e.key in ("Backspace", "Delete"):
            self._backspace()

    # ---------- главный экран ----------
    def _rebuild_main(self):
        today = dt.date.today()
        if today != self.day:
            self.day = today
            self.is_fast = today.weekday() in (2, 4)
            self.checked = set()
            self.follow = True
        self.p = PALETTES[self.dark]
        self.page.theme_mode = ft.ThemeMode.DARK if self.dark else ft.ThemeMode.LIGHT
        self.page.bgcolor = self.p["bg"]
        self._mount(self._main_view())

    def _main_view(self):
        p = self.p
        self.nodes = {}
        self.list_col = None

        cur = self._now_index()
        if self.follow:
            self.idx = cur if cur is not None else self._next_index()
        self.last_cur = cur

        section = ft.Row([
            ft.Text("Приёмы пищи", size=10, weight=ft.FontWeight.W_700, color=p["sub"]),
        ], vertical_alignment=ft.CrossAxisAlignment.CENTER)

        footer = ft.Container(
            content=ft.Text("Мир в семье важнее строгости.",
                            size=9.5, color=p["sub"], text_align=ft.TextAlign.CENTER),
        )

        return ft.Container(
            expand=True, bgcolor=p["bg"],
            padding=ft.Padding.symmetric(horizontal=16, vertical=12),
            content=ft.Column([
                self._hero_card(),
                self._foods_row(),
                section,
                self._timeline(),
                footer,
            ], spacing=10, expand=True,
                horizontal_alignment=ft.CrossAxisAlignment.STRETCH),
        )

    def _mini_btn(self, icon, handler, color):
        return ft.Container(
            width=26, height=26, border_radius=13, alignment=ft.Alignment.CENTER,
            on_click=handler,
            content=ft.Icon(icon, size=15, color=color),
        )

    def _pill(self, text, bg, fg):
        return ft.Container(
            content=ft.Text(text, size=9, weight=ft.FontWeight.W_600, color=fg),
            bgcolor=bg, padding=ft.Padding.symmetric(horizontal=9, vertical=5),
            border_radius=20,
        )

    def _hero_card(self):
        p = self.p
        d = self.day
        week = self._fast_week(d)
        title = f"Седмица {week}" if week else "Вне поста"

        pct, right = self._progress()
        self.bar_track = p["hero_ghost"]
        self.bar_left = ft.Text(f"Пост · {int(pct * 100)}%", size=9.5,
                                weight=ft.FontWeight.W_600, color=p["hero_muted"])
        self.bar_right = ft.Text(right, size=9.5, color=p["hero_muted"])
        self.bar_host = ft.Container(content=self._bar(pct, self.bar_track), height=4)

        type_txt = "Постный день" if self.is_fast else "Обычный день"

        return ft.Container(
            bgcolor=p["hero"], border_radius=22,
            padding=ft.Padding.symmetric(horizontal=16, vertical=13),
            content=ft.Column([
                ft.Row([
                    ft.Text(f"{WEEKDAYS[d.weekday()].upper()} · {d.day} {MONTHS[d.month - 1].upper()}",
                            size=9, weight=ft.FontWeight.W_600, color=p["hero_muted"]),
                    ft.Container(expand=True),
                    self._mini_btn(ft.Icons.LIGHT_MODE if self.dark else ft.Icons.DARK_MODE,
                                   self._toggle_theme, p["hero_muted"]),
                    self._mini_btn(ft.Icons.LOCK_OUTLINE, self._lock, p["hero_muted"]),
                ], spacing=2, vertical_alignment=ft.CrossAxisAlignment.CENTER),
                ft.Text(title, size=18, weight=ft.FontWeight.W_700, color=p["hero_ink"]),
                ft.Row([
                    self._pill("Рождественский пост", p["hero_pill"], p["hero_pill_ink"]),
                    self._pill(type_txt, p["hero_ghost"], p["hero_ink"]),
                ], spacing=6, run_spacing=6, wrap=True),
                ft.Column([
                    ft.Row([self.bar_left, ft.Container(expand=True), self.bar_right]),
                    self.bar_host,
                ], spacing=6, horizontal_alignment=ft.CrossAxisAlignment.STRETCH),
            ], spacing=8, horizontal_alignment=ft.CrossAxisAlignment.STRETCH),
        )

    def _foods_row(self):
        p = self.p
        foods = [
            (_mi("SET_MEAL"), False),
            (_mi("EGG_ALT_OUTLINED"), self.is_fast),
            (_mi("KEBAB_DINING"), self.is_fast),
            (_mi("LOCAL_DRINK"), self.is_fast),
        ]
        return ft.Row([self._food_badge(ic, b) for ic, b in foods],
                      spacing=8, alignment=ft.MainAxisAlignment.START)

    def _food_badge(self, icon, banned):
        p = self.p
        controls = [
            ft.Container(width=32, height=32, border_radius=16, bgcolor=p["soft"],
                         border=ft.Border.all(width=1, color=p["line"]),
                         alignment=ft.Alignment.CENTER,
                         content=ft.Icon(icon, size=15, color=p["sub"])),
        ]
        if banned:
            controls.append(ft.Container(
                width=30, height=2, border_radius=1, bgcolor=p["danger"],
                rotate=ft.Rotate(angle=-0.79),
            ))
        return ft.Stack(controls=controls, alignment=ft.Alignment.CENTER,
                        width=32, height=32)

    def _bar(self, value, track=None):
        p = self.p
        left = min(1000, max(0, int(round(value * 1000))))
        parts = []
        if left > 0:
            parts.append(ft.Container(expand=left, height=4, bgcolor=p["accent"], border_radius=2))
        if 1000 - left > 0:
            parts.append(ft.Container(expand=1000 - left, height=4,
                                      bgcolor=track or p["line"], border_radius=2))
        return ft.Container(
            height=4, border_radius=2, clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
            content=ft.Row(parts, spacing=0),
        )

    # ---------- лента приёмов ----------
    def _timeline(self):
        self.heights = [self._row_height(i) for i in range(len(SCHEDULE))]
        self.list_col = ft.Column(
            [self._meal_row(i) for i in range(len(SCHEDULE))],
            spacing=0, scroll=ft.ScrollMode.AUTO, expand=True,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
        )
        self.page.run_task(self._center)
        return self.list_col

    def _meal_row(self, i):
        p = self.p
        m = SCHEDULE[i]
        nm = self._now_min()
        done = m["id"] in self.checked or nm >= m["end"]
        now = m["start"] <= nm < m["end"]
        active = i == self.idx
        data = CONTENT["fast" if self.is_fast else "ordinary"][m["id"]]

        if done:
            node = ft.Container(
                width=30, height=30, border_radius=15, bgcolor=p["accent"],
                alignment=ft.Alignment.CENTER,
                on_click=lambda e, j=i: self._toggle(j),
                content=ft.Icon(ft.Icons.CHECK, size=16, color=p["bg"]),
            )
        elif now:
            node = ft.Container(
                width=30, height=30, border_radius=15, bgcolor=p["accent_soft"],
                border=ft.Border.all(width=1.6, color=p["accent"]),
                alignment=ft.Alignment.CENTER,
                on_click=lambda e, j=i: self._toggle(j),
                content=ft.Container(width=7, height=7, border_radius=4, bgcolor=p["accent"]),
            )
        else:
            node = ft.Container(
                width=30, height=30, border_radius=15,
                border=ft.Border.all(width=1.2, color=p["line"]),
                alignment=ft.Alignment.CENTER,
                on_click=lambda e, j=i: self._toggle(j),
                content=ft.Container(width=5, height=5, border_radius=3, bgcolor=p["line"]),
            )
        self.nodes[i] = node

        h = self.heights[i] if i < len(self.heights) else 92
        conn_h = max(10, h - 36)
        if i == len(SCHEDULE) - 1:
            conn = ft.Container(height=conn_h, width=2)
        elif done or now:
            conn = ft.Container(width=2, height=conn_h, bgcolor=p["accent"], border_radius=1)
        else:
            n = max(2, int(conn_h / 11))
            conn = ft.Column(
                [ft.Container(width=3, height=3, border_radius=2, bgcolor=p["line"])
                 for _ in range(n)],
                spacing=7, tight=True, width=30,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            )

        if active:
            body = ft.Container(
                bgcolor=p["soft"], border_radius=16,
                padding=ft.Padding.symmetric(horizontal=12, vertical=12),
                on_click=lambda e, j=i: self._select(j),
                content=ft.Column([
                    ft.Text(m["time"], size=9.5, weight=ft.FontWeight.W_600,
                            color=p["accent"] if (done or now) else p["sub"]),
                    ft.Text(m["title"], size=14.5, weight=ft.FontWeight.W_700, color=p["ink"]),
                    self._bullets(m["id"]),
                ], spacing=7, horizontal_alignment=ft.CrossAxisAlignment.STRETCH),
            )
        else:
            dim = not done and not now
            body = ft.Container(
                on_click=lambda e, j=i: self._select(j),
                opacity=0.45 if dim else 1,
                padding=ft.Padding.only(top=1, bottom=1),
                content=ft.Column([
                    ft.Text(m["time"], size=9.5, weight=ft.FontWeight.W_600,
                            color=p["accent"] if (done or now) else p["sub"]),
                    ft.Text(m["title"], size=14.5,
                            weight=ft.FontWeight.W_600 if dim else ft.FontWeight.W_700,
                            color=p["ink"] if (done or now) else p["sub"]),
                    ft.Text(data[0][1], size=11, color=p["sub"], max_lines=1,
                            overflow=ft.TextOverflow.ELLIPSIS),
                ], spacing=4, horizontal_alignment=ft.CrossAxisAlignment.STRETCH),
            )

        return ft.Row([
            ft.Column([node, ft.Container(height=5), conn], spacing=0, tight=True,
                      width=30, horizontal_alignment=ft.CrossAxisAlignment.CENTER),
            ft.Container(expand=True, padding=ft.Padding.only(left=12, bottom=14),
                         content=body),
        ], spacing=0, vertical_alignment=ft.CrossAxisAlignment.START)

    def _bullets(self, mid):
        p = self.p
        data = CONTENT["fast" if self.is_fast else "ordinary"][mid]
        dot_color = p["fast"] if self.is_fast else p["accent"]
        rows = []
        for label, text in data:
            rows.append(ft.Row([
                ft.Container(width=5, height=5, border_radius=3, bgcolor=dot_color,
                             margin=ft.Margin.only(top=6)),
                ft.Text(spans=[
                    ft.TextSpan(f"{label}. ", style=ft.TextStyle(
                        weight=ft.FontWeight.W_700, size=12, color=p["ink"])),
                    ft.TextSpan(text, style=ft.TextStyle(size=12, color=p["sub"])),
                ], expand=True),
            ], spacing=8, vertical_alignment=ft.CrossAxisAlignment.START))
        return ft.Column(rows, spacing=8)

    def _select(self, i):
        if i == self.idx:
            return
        self.idx = i
        self.follow = False
        self._rebuild_list()

    def _toggle(self, i):
        mid = SCHEDULE[i]["id"]
        if mid in self.checked:
            self.checked.discard(mid)
        else:
            self.checked.add(mid)
        self.idx = i
        self.follow = False
        self._rebuild_list()

    def _rebuild_list(self):
        if self.list_col is None:
            return
        self.heights = [self._row_height(i) for i in range(len(SCHEDULE))]
        self.nodes = {}
        self.list_col.controls = [self._meal_row(i) for i in range(len(SCHEDULE))]
        try:
            self.page.update()
        except Exception:
            return
        self.page.run_task(self._center)

    # ---------- прокрутка к центру ----------
    async def _center(self):
        await asyncio.sleep(0.12)
        try:
            if self.list_col is not None:
                self.list_col.scroll_to(offset=self._offset_for(self.idx), duration=260)
        except Exception:
            pass

    def _offset_for(self, i):
        before = sum(self._row_height(k) for k in range(i))
        h = self._row_height(i)
        return max(0, int(before + h / 2 - self._viewport() / 2))

    def _viewport(self):
        try:
            h = self.page.height or 880
        except Exception:
            h = 880
        return max(220, h - 330)

    def _content_width(self):
        try:
            pw = self.page.width or 430
        except Exception:
            pw = 430
        return max(180, pw - 86)

    @staticmethod
    def _lines(text, size, width):
        cpl = max(6, int(width / (size * 0.52)))
        return max(1, (len(text) + cpl - 1) // cpl)

    def _row_height(self, i):
        m = SCHEDULE[i]
        w = self._content_width()
        if i == self.idx:
            h = 26 + 13 + 20 + 12
            data = CONTENT["fast" if self.is_fast else "ordinary"][m["id"]]
            for label, text in data:
                h += self._lines(label + ". " + text, 12, w) * 17 + 10
            return h
        return 16 + 13 + 20 + 4 + 15 + 16

    # ---------- тема и блокировка ----------
    def _toggle_theme(self, e):
        self.dark = not self.dark
        self.p = PALETTES[self.dark]
        self._rebuild_main()

    def _lock(self, e):
        self.unlocked = False
        self._mount(self._lock_view())

    # ---------- время ----------
    def _now_min(self):
        n = dt.datetime.now()
        return n.hour * 60 + n.minute

    def _now_index(self):
        nm = self._now_min()
        for i, m in enumerate(SCHEDULE):
            if m["start"] <= nm < m["end"]:
                return i
        return None

    def _next_meal(self):
        nm = self._now_min()
        for i, m in enumerate(SCHEDULE):
            if m["start"] > nm:
                return i, m["start"] - nm
        return 0, 480 + 1440 - nm

    def _next_index(self):
        return self._next_meal()[0]

    def _fast_pct(self):
        d = self.day
        year = d.year if (d.month, d.day) >= (11, 28) else d.year - 1
        start = dt.date(year, 11, 28)
        end = dt.date(year + 1, 1, 6)
        total = max(1, (end - start).days)
        return min(1.0, max(0.0, (d - start).days / total))

    def _progress(self):
        nm = self._now_min()
        cur = self._now_index()
        if cur is None:
            nxt, left = self._next_meal()
            right = f"до {self._hhmm(SCHEDULE[nxt]['start'] % 1440)} · {self._left(left)}"
        else:
            end = SCHEDULE[cur]["end"]
            right = f"до {self._hhmm(end % 1440)} · {self._left(end - nm)}"
        return self._fast_pct(), right

    @staticmethod
    def _left(m):
        m = max(0, int(m))
        h, mm = divmod(m, 60)
        if h and mm:
            return f"{h} ч {mm} мин"
        if h:
            return f"{h} ч"
        return f"{mm} мин"

    @staticmethod
    def _hhmm(m):
        m %= 1440
        return f"{m // 60:02d}:{m % 60:02d}"

    @staticmethod
    def _fast_week(d):
        year = d.year if (d.month, d.day) >= (11, 28) else d.year - 1
        start = dt.date(year, 11, 28)
        if d < start or d > dt.date(year + 1, 1, 6):
            return None
        return (d - start).days // 7 + 1

    # ---------- тикер ----------
    async def _ticker(self):
        while True:
            await asyncio.sleep(30)
            if not self.unlocked:
                continue
            try:
                self._tick()
            except Exception:
                pass

    def _tick(self):
        if dt.date.today() != self.day:
            self._rebuild_main()
            return
        cur = self._now_index()
        if cur != self.last_cur:
            self._rebuild_main()
            return
        pct, right = self._progress()
        if self.bar_host is not None:
            self.bar_host.content = self._bar(pct, self.bar_track)
            self.bar_left.value = f"Пост · {int(pct * 100)}%"
            self.bar_right.value = right
            self.page.update()


def main(page: ft.Page):
    page.title = "ЕЗСП 3.0"
    page.padding = 0
    page.spacing = 0
    try:
        page.window.width = 430
        page.window.height = 880
        page.window.min_width = 360
        page.window.min_height = 620
    except Exception:
        try:
            page.window_width = 430
            page.window_height = 880
        except Exception:
            pass

    EzspApp(page).start()


if __name__ == "__main__":
    # Запуск в отдельном окне Flet Desktop.
    ft.run(main, view=ft.AppView.FLET_APP)