# iOS Profile V2 7.15.3 by @nufxa (https://t.me/nufxa)
# Glassify Extension API 5 adapter; original engine loaded through the pinned catalog DEX API.

GLASSIFY_EXTENSION = {'id': 'ios_profile_glass',
 'name': 'iOS Profile V2',
 'description': 'Оригинальный движок iOS Profile V2: стекло, цвет аватарки, круглые кнопки, '
                'подарки и реакция на музыку.',
 'author': '@nufxa',
 'detail_layout': 'sections',
 'avatar_emoji_id': '5472367477084134145',
 'author_url': 'https://t.me/nufxa',
 'version': '1.1',
 'api': 5,
 'min_glassify': '0.6.0',
 'min_exteragram': '13.2.2'}

ENGINE_VERSION = "7.15.3"
DEX_CLASS = "com.profilev2.Bridge"
DEX_SIZE = 253128
DEX_SHA256 = "3a9f543643cfa457b1e687db04ff22d688931d332c79f6d81f0717d1ee62d198"
DEX_URL = (
    "https://raw.githubusercontent.com/v06000508-wq/Glassify/main/"
    "extensions/ios_profile_glass/1.1/payload/profile-v2.b64"
)

TEXT = {'ru': {'sec_main': 'Основные',
        'enabled': ('Включить оформление профиля', 'Оформление профиля в стиле Telegram для iOS'),
        'adaptive_avatar_color': ('Цвет фона из аватарки', 'Если у профиля не задан собственный цвет'),
        'palette_style': 'Палитра',
        'palettes': ['Авто', 'Яркая', 'Тёмная', 'Спокойная'],
        'sec_glass': 'Оформление',
        'ui_style': 'Стиль оформления',
        'ui_styles': ['Нативный', 'Классический'],
        'circular_action_buttons': ('Круглые кнопки действий', 'Круглые стеклянные кнопки с подписями'),
        'liquid_glass': ('Эффект стекла', 'Размытие и нативные блики Telegram'),
        'glass_cards': ('Прозрачные карточки', 'Единый стиль блоков информации на фоне профиля'),
        'beta_glass_header': ('Стеклянная шапка (Beta)',
                              'Для старых версий: живой блюр за шапкой (в 13.2+ используется нативный)'),
        'sec_motion': 'Подарки и музыка',
        'floating_gift_bubbles': ('Пузыри подарков',
                                  'Свободные 3D-пузыри вокруг аватарки, можно перетаскивать'),
        'dancing_music_sync': ('Реакция на музыку', 'Эквалайзер и анимация в такт живому звуку'),
        'sub_music': 'Музыка и ритм',
        'beat_jump_strength': 'Сила прыжков в ритм',
        'beat_jumps': ['Выкл (0%)',
                       'Мягкая (50%)',
                       'Обычная (100%)',
                       'Сильная (150%)',
                       'Максимальная (200%)'],
        'beat_sensitivity': 'Чувствительность к басу',
        'beat_sens_items': ['Низкая', 'Обычная', 'Высокая', 'Очень высокая'],
        'beat_sync_offset': 'Синхронизация ритма',
        'beat_off_items': ['Авто',
                           'Раньше (−80 мс)',
                           'Чуть раньше (−40 мс)',
                           'Чуть позже (+40 мс)',
                           'Позже (+80 мс)'],
        'avatar_pulse_strength': 'Пульсация аватарки под бит',
        'av_pulses': ['Выкл (0%)', 'Мягкая (50%)', 'Обычная (100%)', 'Сильная (160%)'],
        'system_music_fallback': ('Внешние плееры', 'Реагировать на музыку из системных плееров'),
        'sub_gifts': 'Подарки и физика',
        'bubble_size': 'Размер пузырей',
        'bub_sizes': ['Компактные (85%)', 'Обычные (100%)', 'Крупные (115%)', 'Большие (130%)'],
        'bubble_orbit_radius': 'Радиус орбиты',
        'orb_rads': ['Близко (85%)', 'Обычный (100%)', 'Широкий (115%)'],
        'bubble_orbit_speed': 'Скорость вращения',
        'orb_spds': ['Медленная (50%)', 'Обычная (100%)', 'Быстрая (160%)', 'Очень быстрая (220%)'],
        'bubble_stretch_strength': 'Сила растягивания',
        'stretches': ['Выкл (0%)', 'Мягкая (60%)', 'Обычная (100%)', 'Сильная (150%)', 'Экстрим (200%)'],
        'bubble_bounce_strength': 'Отскок от стен и углов',
        'bounces': ['Мягкий', 'Обычный', 'Упругий', 'Максимальный'],
        'avatar_rim_mode': 'Подсветка края аватарки',
        'av_rims': ['Рядом с подарком (iOS)', 'Полное кольцо', 'Выключена'],
        'avatar_rim_color': 'Цвет обводки аватарки',
        'av_rim_cols': ['Цвет подарка (iOS)', 'Насыщенный цвет подарка', 'Белый'],
        'gift_real_patterns': ('Фон и узор подарков',
                               'Показывать оригинальный фон и узор внутри пузыря'),
        'interactive_bubbles': ('Перетаскивание и бросок',
                                'Свободно тянуть и кидать каждый подарок отдельно'),
        'sub_ui': 'Стекло и интерфейс',
        'glass_intensity': 'Интенсивность стекла',
        'intensities': ['Сбалансированная', 'Мягкая', 'Выраженная'],
        'rim_style': 'Блик по краю кнопок',
        'rims': ['Обычный', 'Яркий', 'Выключен'],
        'gpu_liquid_glass': ('GPU-размытие и преломление',
                             'GPU-размытие на Android 12+, преломление на Android 13+; ниже — '
                             'упрощённый режим'),
        'glass_nav_pills': ('Стеклянные кнопки шапки', 'Круглое стекло под кнопками «Назад» и меню'),
        'lowercase_labels': ('Строчные подписи кнопок', 'Подписи под кнопками в нижнем регистре'),
        'liquid_press_swell': ('Упругие нажатия', 'Пружинная отдача кнопок и капсул при касании'),
        'header_align_mode': 'Имя в свёрнутой шапке',
        'hdr_aligns': ['По центру (13.2)', 'Слева'],
        'seamless_expanded_fade': ('Плавный край фото',
                                   'Мягкий переход нижней границы развёрнутого фото'),
        'center_expanded_title': ('Центрировать имя на фото',
                                  'Имя и статус по центру на развёрнутой аватарке')},
 'en': {'sec_main': 'General',
        'enabled': ('Enable profile design', 'Telegram iOS-style profile design'),
        'adaptive_avatar_color': ('Backdrop color from avatar',
                                  'Used when no custom profile color is set'),
        'palette_style': 'Palette',
        'palettes': ['Auto', 'Vivid', 'Dark', 'Muted'],
        'sec_glass': 'Appearance',
        'ui_style': 'Design style',
        'ui_styles': ['Native', 'Classic'],
        'circular_action_buttons': ('Circular action buttons', 'Round glass action buttons with labels'),
        'liquid_glass': ('Glass effect', 'Native Telegram blur and edge highlights'),
        'glass_cards': ('Translucent cards', 'Unified tinted info blocks on the profile backdrop'),
        'beta_glass_header': ('Glass header (Beta)',
                              'For older versions: live header blur (13.2+ uses native progressive '
                              'glass)'),
        'sec_motion': 'Gifts & Music',
        'floating_gift_bubbles': ('Gift bubbles', 'Interactive 3D gift bubbles around the avatar'),
        'dancing_music_sync': ('Music reaction', 'Equalizer and motion synced to live audio beats'),
        'sub_music': 'Music & Beat',
        'beat_jump_strength': 'Beat bounce strength',
        'beat_jumps': ['Off (0%)', 'Soft (50%)', 'Normal (100%)', 'Strong (150%)', 'Max (200%)'],
        'beat_sensitivity': 'Bass sensitivity',
        'beat_sens_items': ['Low', 'Normal', 'High', 'Very high'],
        'beat_sync_offset': 'Beat sync timing',
        'beat_off_items': ['Auto',
                           'Earlier (−80 ms)',
                           'Slightly earlier (−40 ms)',
                           'Slightly later (+40 ms)',
                           'Later (+80 ms)'],
        'avatar_pulse_strength': 'Avatar beat pulse',
        'av_pulses': ['Off (0%)', 'Soft (50%)', 'Normal (100%)', 'Strong (160%)'],
        'system_music_fallback': ('External players', 'Also react to audio from external music apps'),
        'sub_gifts': 'Gifts & Physics',
        'bubble_size': 'Bubble size',
        'bub_sizes': ['Compact (85%)', 'Normal (100%)', 'Large (115%)', 'Extra large (130%)'],
        'bubble_orbit_radius': 'Orbit radius',
        'orb_rads': ['Close (85%)', 'Normal (100%)', 'Wide (115%)'],
        'bubble_orbit_speed': 'Orbit speed',
        'orb_spds': ['Slow (50%)', 'Normal (100%)', 'Fast (160%)', 'Very fast (220%)'],
        'bubble_stretch_strength': 'Stretch elasticity',
        'stretches': ['Off (0%)', 'Soft (60%)', 'Normal (100%)', 'Strong (150%)', 'Extreme (200%)'],
        'bubble_bounce_strength': 'Wall bounce elasticity',
        'bounces': ['Soft', 'Normal', 'Bouncy', 'Maximum'],
        'avatar_rim_mode': 'Avatar edge highlight',
        'av_rims': ['Near gifts only (iOS)', 'Full ring', 'Off'],
        'avatar_rim_color': 'Avatar rim color',
        'av_rim_cols': ['Gift color (iOS)', 'Vivid gift color', 'White'],
        'gift_real_patterns': ('Gift backdrop & pattern',
                               "Show each gift's real backdrop and pattern inside"),
        'interactive_bubbles': ('Drag & throw gifts', 'Grab and fling each gift bubble independently'),
        'sub_ui': 'Glass & Interface',
        'glass_intensity': 'Glass intensity',
        'intensities': ['Balanced', 'Subtle', 'Strong'],
        'rim_style': 'Button edge highlight',
        'rims': ['Normal', 'Bright', 'Off'],
        'gpu_liquid_glass': ('GPU blur & refraction',
                             'GPU blur on Android 12+, refraction on Android 13+; simplified fallback '
                             'below Android 12'),
        'glass_nav_pills': ('Glass header buttons', 'Circular glass behind Back and menu icons'),
        'lowercase_labels': ('Lowercase button labels', 'Show action captions in lowercase like iOS'),
        'liquid_press_swell': ('Elastic press feedback',
                               'Springy response when pressing buttons and pills'),
        'header_align_mode': 'Collapsed header title',
        'hdr_aligns': ['Centered (13.2)', 'Left-aligned'],
        'seamless_expanded_fade': ('Expanded photo fade',
                                   'Soft bottom fade when viewing full-bleed photo'),
        'center_expanded_title': ('Center expanded title', 'Center name and status on expanded avatar')}}

OPTION_LAYOUT = [('header', 'sec_main'),
 ('sw', 'enabled', True),
 ('sw', 'adaptive_avatar_color', True),
 ('sel', 'palette_style', 'palettes', 0),
 ('header', 'sec_glass'),
 ('sel', 'ui_style', 'ui_styles', 0),
 ('sw', 'circular_action_buttons', True),
 ('sw', 'liquid_glass', True),
 ('sw', 'glass_cards', True),
 ('sw', 'beta_glass_header', False),
 ('header', 'sec_motion'),
 ('sw', 'floating_gift_bubbles', True),
 ('sw', 'dancing_music_sync', True),
 ('header', 'sub_music'),
 ('sel', 'beat_jump_strength', 'beat_jumps', 2),
 ('sel', 'beat_sensitivity', 'beat_sens_items', 1),
 ('sel', 'beat_sync_offset', 'beat_off_items', 0),
 ('sel', 'avatar_pulse_strength', 'av_pulses', 2),
 ('sw', 'system_music_fallback', True),
 ('header', 'sub_gifts'),
 ('sel', 'bubble_size', 'bub_sizes', 1),
 ('sel', 'bubble_orbit_radius', 'orb_rads', 1),
 ('sel', 'bubble_orbit_speed', 'orb_spds', 1),
 ('sel', 'bubble_stretch_strength', 'stretches', 2),
 ('sel', 'bubble_bounce_strength', 'bounces', 1),
 ('sel', 'avatar_rim_mode', 'av_rims', 0),
 ('sel', 'avatar_rim_color', 'av_rim_cols', 0),
 ('sw', 'gift_real_patterns', True),
 ('sw', 'interactive_bubbles', True),
 ('header', 'sub_ui'),
 ('sel', 'header_align_mode', 'hdr_aligns', 0),
 ('sel', 'glass_intensity', 'intensities', 0),
 ('sel', 'rim_style', 'rims', 0),
 ('sw', 'gpu_liquid_glass', True),
 ('sw', 'glass_nav_pills', True),
 ('sw', 'lowercase_labels', True),
 ('sw', 'liquid_press_swell', True),
 ('sw', 'seamless_expanded_fade', True),
 ('sw', 'center_expanded_title', True)]

def as_int(value, default=0):
    try:
        return int(value) if value is not None else default
    except (TypeError, ValueError):
        return default


def read_value(api, key, default):
    value = api.get_setting(key, "v%d" % int(default))
    if isinstance(value, str) and value.startswith("v"):
        return as_int(value[1:], int(default))
    return as_int(value, int(default))


def build_config(api, overrides=None):
    def get(key, default):
        if overrides is not None and key in overrides:
            return overrides[key]
        return read_value(api, key, default)

    glass_on = bool(get("liquid_glass", True))
    gifts_on = bool(get("floating_gift_bubbles", True))
    music_on = bool(get("dancing_music_sync", True))
    classic = 1 if as_int(get("ui_style", 0), 0) == 1 else 0
    return {
        "enabled": 1 if bool(get("enabled", True)) else 0,
        "avatar_color": 1 if bool(get("adaptive_avatar_color", True)) else 0,
        "circle_btns": 1 if bool(get("circular_action_buttons", True)) else 0,
        "liquid_glass": 1 if glass_on else 0,
        "gift_bubbles": 1 if gifts_on else 0,
        "bubble_drag": 1 if (gifts_on and bool(get("interactive_bubbles", True))) else 0,
        "music_dance": 1 if music_on else 0,
        "sys_music": 1 if (music_on and bool(get("system_music_fallback", True))) else 0,
        "glass_cards": 1 if bool(get("glass_cards", True)) else 0,
        "nav_pills": 1 if (glass_on and bool(get("glass_nav_pills", True))) else 0,
        "media_tabs": classic,
        "exp_fade": 1 if bool(get("seamless_expanded_fade", True)) else 0,
        "exp_center": 1 if bool(get("center_expanded_title", True)) else 0,
        "lower_labels": 1 if bool(get("lowercase_labels", True)) else 0,
        "press_swell": 1 if bool(get("liquid_press_swell", True)) else 0,
        "gpu_glass": 1 if (glass_on and bool(get("gpu_liquid_glass", True))) else 0,
        "gift_patterns": 1 if (gifts_on and bool(get("gift_real_patterns", True))) else 0,
        "classic_style": classic,
        "palette": as_int(get("palette_style", 0), 0),
        "glass_str": as_int(get("glass_intensity", 0), 0),
        "rim_style": as_int(get("rim_style", 0), 0),
        "beat_jump": as_int(get("beat_jump_strength", 2), 2),
        "beat_sens": as_int(get("beat_sensitivity", 1), 1),
        "beat_off": as_int(get("beat_sync_offset", 0), 0),
        "av_pulse": as_int(get("avatar_pulse_strength", 2), 2),
        "bub_size": as_int(get("bubble_size", 1), 1),
        "orb_rad": as_int(get("bubble_orbit_radius", 1), 1),
        "orb_spd": as_int(get("bubble_orbit_speed", 1), 1),
        "bub_stretch": as_int(get("bubble_stretch_strength", 2), 2),
        "bub_bounce": as_int(get("bubble_bounce_strength", 1), 1),
        "av_rim": as_int(get("avatar_rim_mode", 0), 0),
        "av_rim_col": as_int(get("avatar_rim_color", 0), 0),
        "beta_hdr": 1 if bool(get("beta_glass_header", False)) else 0,
        "hdr_align": as_int(get("header_align_mode", 0), 0),
    }

def language(api):
    try:
        controller = api.find_class("org.telegram.messenger.LocaleController")
        locale = controller.getInstance().getCurrentLocale()
        return "ru" if str(locale.getLanguage()).lower().startswith("ru") else "en"
    except Exception:
        return "ru"


def create_schema(api):
    lang = language(api)
    text = TEXT[lang]
    result = []
    for row in OPTION_LAYOUT:
        kind, key = row[0], row[1]
        if kind == "header":
            result.append({"type": "divider", "text": text[key]})
            continue
        if kind == "sw":
            title, subtext = text[key]
            default = int(row[2]) if len(row) > 2 else 1
            options = ["Выключено", "Включено"] if lang == "ru" else ["Off", "On"]
        else:
            title, subtext = text[key], ""
            options = text[row[2]]
            default = row[3] if len(row) > 3 else 0
        result.append({"type": "choice", "key": key, "text": title,
                       "subtext": subtext, "default": "v%d" % default,
                       "options": [{"value": "v%d" % index, "text": label}
                                   for index, label in enumerate(options)]})
    return result


# Native Telegram sections on the extension's own Glassify detail screen.
def create_sections(api):
    lang = language(api)
    grouped = {}
    current = None
    for row, item in zip(OPTION_LAYOUT, create_schema(api)):
        if row[0] == "header":
            current = row[1]
            grouped[current] = []
        else:
            grouped[current].append(item)
    grouped["sub_gifts"].insert(0, grouped["sec_motion"][0])
    grouped["sub_music"].insert(0, grouped["sec_motion"][1])
    ru = lang == "ru"
    return [
        {"id": "general", "title": "Основные" if ru else "General", "items": grouped["sec_main"]},
        {"id": "appearance", "title": "Оформление" if ru else "Appearance", "items": grouped["sec_glass"] + grouped["sub_ui"]},
        {"id": "gifts", "title": "Подарки" if ru else "Gifts", "items": grouped["sub_gifts"]},
        {"id": "music", "title": "Музыка" if ru else "Music", "items": grouped["sub_music"]},
    ]


class ProfileRuntime:
    def __init__(self, api):
        self.api = api
        self.handle = None
        self.last_config = None

    def command(self, text):
        value = self.api.call_embedded_dex(self.handle, "cmd", [text])
        return "" if value is None else str(value)

    def apply_settings(self, key=None, value=None):
        overrides = None
        if key is not None and isinstance(value, str) and value.startswith("v"):
            overrides = {key: as_int(value[1:])}
        config = build_config(self.api, overrides)
        line = "cfg:" + ";".join("%s=%d" % (key, config[key]) for key in sorted(config))
        if line != self.last_config:
            self.command(line)
            self.last_config = line

    def start(self):
        app = self.api.find_class("org.telegram.messenger.ApplicationLoader")
        context = app.applicationContext if app is not None else None
        if context is None:
            raise RuntimeError("Контекст exteraGram недоступен")
        self.handle = self.api.load_remote_dex([DEX_URL], DEX_SHA256, DEX_SIZE, DEX_CLASS)
        try:
            self.api.call_embedded_dex(self.handle, "init", [context, self.handle["path"]])
            if self.command("version") != ENGINE_VERSION:
                raise RuntimeError("Несовместимая версия движка профиля")
            self.api.register_settings_sections(create_sections(self.api), self.apply_settings)
            self.apply_settings()
            count = as_int(self.command("engine:start"))
            if count <= 0:
                raise RuntimeError("Не удалось установить хуки профиля")
            self.api.log("Profile engine started: %d hooks" % count)
        except Exception:
            self.stop()
            raise

    def stop(self):
        handle = self.handle
        self.handle = None
        self.last_config = None
        if handle is not None:
            try:
                self.api.call_embedded_dex(handle, "unload", [])
            except Exception as exc:
                self.api.log("Profile engine unload failed: " + str(exc))
            finally:
                self.api.unload_embedded_dex(handle)


runtime = None


def on_load(api):
    global runtime
    current = ProfileRuntime(api)
    current.start()
    runtime = current


def on_unload(api):
    global runtime
    current = runtime
    runtime = None
    if current is not None:
        current.stop()
