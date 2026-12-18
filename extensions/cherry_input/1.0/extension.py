# SPDX-License-Identifier: GPL-3.0-or-later
# Python adaptation of the iOS input layout in arsLan4k1390/Cherrygram.
# Reference: 1e1d11303c954ef614f47fcc3fc78d92d5e438d8, ChatActivityEnterView
# and ChatInputViewsContainer. Uses exteraGram's own controls and blur3.
GLASSIFY_EXTENSION = {
    "id": "cherry_input",
    "name": "Vanila iOS Input",
    "version": "1.0",
    "api": 5,
    "min_glassify": "0.6.0",
    "min_exteragram": "13.2.2",
    "description": "Стеклянная панель ввода в стиле iOS с регулировкой высоты.",
    "avatar_emoji_id": "5343781670979925711",
    "detail_layout": "sections",
}

_runtime = None
_DRAW = "vanila_input_drawing"
_CANVAS = "vanila_input_canvas"
_HEIGHT_KEY = "panel_height"
_MIN_HEIGHT = 40
_DEFAULT_HEIGHT = 44
_MAX_HEIGHT = 56
_SLIDER_TAG = "vanila_input_height_slider"
_SEND_ICON_KEY = "send_icon"


def _height(value):
    try:
        return max(_MIN_HEIGHT, min(_MAX_HEIGHT, int(value)))
    except (TypeError, ValueError):
        return _DEFAULT_HEIGHT


def _method(clazz, name, count):
    for method in clazz.getDeclaredMethods():
        if str(method.getName()) == name and len(method.getParameterTypes()) == count:
            method.setAccessible(True)
            return method
    raise RuntimeError(str(clazz.getName()) + "." + name)


def _visible(view):
    return view is not None and view.getVisibility() == 0


def _position(view, ancestor):
    x, y = 0.0, 0.0
    for _ in range(10):
        if view == ancestor:
            return x, y
        parent = view.getParent()
        if parent is None or not hasattr(parent, "getScrollX"):
            return None
        x += view.getX() - parent.getScrollX()
        y += view.getY() - parent.getScrollY()
        view = parent
    return None


class _HeightPage:
    def __init__(self, runtime):
        self.runtime = runtime
        self.api = runtime.api

    def create(self, context, provider):
        ui, dp = self.api.ui_class, self.api.dp
        Linear = ui("android.widget.LinearLayout")
        Frame = ui("android.widget.FrameLayout")
        LinearParams = ui("android.widget.LinearLayout$LayoutParams")
        FrameParams = ui("android.widget.FrameLayout$LayoutParams")
        Image = ui("android.widget.ImageView")
        ScaleType = ui("android.widget.ImageView$ScaleType")
        Text = ui("android.widget.TextView")
        Gradient = ui("android.graphics.drawable.GradientDrawable")
        colors = {key: self.api.ui_theme_color(key, provider)
                  for key in ("text", "secondary", "accent", "surface", "background")}

        def rounded(color, radius, rim=None):
            shape = Gradient()
            shape.setColor(color)
            shape.setCornerRadius(float(dp(radius)))
            if rim is not None:
                shape.setStroke(dp(1), rim)
            return shape

        def label(text, size, color):
            view = Text(context)
            view.setText(text)
            view.setTextSize(float(size))
            view.setTextColor(color)
            view.setGravity(17)
            return view

        root = Linear(context)
        root.setOrientation(1)
        root.setPadding(dp(12), dp(12), dp(12), dp(6))
        root.setBackground(rounded(colors["background"], 22))

        preview = Frame(context)
        preview.setBackground(rounded(colors["surface"], 18))
        preview.setClipToOutline(True)
        root.addView(preview, LinearParams(-1, dp(100)))
        try:
            wallpaper = self.api.find_class("org.telegram.ui.ActionBar.Theme").getCachedWallpaperNonBlocking()
            constant = wallpaper.getConstantState() if wallpaper is not None else None
            if constant is not None:
                picture = Image(context)
                picture.setScaleType(ScaleType.CENTER_CROP)
                picture.setImageDrawable(constant.newDrawable(context.getResources()).mutate())
                preview.addView(picture, FrameParams(-1, -1))
        except Exception:
            pass

        row = Linear(context)
        row.setGravity(16)
        row.setPadding(dp(8), 0, dp(8), 0)
        row.setTag("vanila_input_preview")
        preview.addView(row, FrameParams(-1, -2, 17))
        resources = context.getResources()

        def icon(names, color):
            view = Image(context)
            view.setScaleType(ScaleType.CENTER)
            for name in names:
                resource = resources.getIdentifier(name, "drawable", context.getPackageName())
                if resource:
                    view.setImageResource(resource)
                    break
            view.setColorFilter(color)
            return view

        # Let some of the wallpaper show through the themed fill.
        fill = (colors["background"] & 0x00ffffff) + 0xE0000000 - 0x100000000
        for index, icons in enumerate((
            ("msg_input_attach2", "input_attach"),
            (),
            ("input_mic", "msg_voice"),
        )):
            if index == 1:
                chip = Linear(context)
                chip.setPadding(dp(12), 0, dp(4), 0)
                text = label("Сообщение", 15, colors["secondary"])
                text.setGravity(8388611 | 16)
                text.setSingleLine(True)
                chip.addView(text, LinearParams(0, -1, 1.0))
                chip.addView(icon(("input_smile",), colors["text"]), LinearParams(dp(32), -1))
                params = LinearParams(0, dp(_DEFAULT_HEIGHT), 1.0)
                params.setMarginStart(dp(6))
                params.setMarginEnd(dp(6))
            else:
                chip = icon(icons, colors["text"])
                params = LinearParams(dp(_DEFAULT_HEIGHT), dp(_DEFAULT_HEIGHT))
            row.addView(chip, params)
            chip.setBackground(rounded(fill, _DEFAULT_HEIGHT / 2.0, colors["surface"]))

        info = Linear(context)
        info.setGravity(16)
        info_params = LinearParams(-1, -2)
        info_params.topMargin = dp(14)
        root.addView(info, info_params)
        title = label("Высота панели", 16, colors["text"])
        title.setGravity(8388611 | 16)
        info.addView(title, LinearParams(0, -2, 1.0))
        value = label("", 15, colors["accent"])
        value.setTag("vanila_input_height_value")
        info.addView(value, LinearParams(-2, -2))

        slider = ui("android.widget.SeekBar")(context)
        slider.setContentDescription("Высота панели")
        slider.setMax(_MAX_HEIGHT - _MIN_HEIGHT)
        slider.setProgress(self.runtime.height - _MIN_HEIGHT)
        if slider.getThumb() is not None:
            slider.getThumb().mutate().setTint(colors["accent"])
        root.addView(slider, LinearParams(-1, dp(48)))
        slider.setTag(_SLIDER_TAG)
        self.render(root, self.runtime.height)

        reset = label("По умолчанию", 14, colors["accent"])
        root.addView(reset, LinearParams(-1, dp(44)))

        def reset_height():
            slider.setProgress(_DEFAULT_HEIGHT - _MIN_HEIGHT)
            self.render(root, _DEFAULT_HEIGHT)
            self.commit(_DEFAULT_HEIGHT)

        self.api.ui_on_click(reset, reset_height)
        return root

    def render(self, root, height):
        row = root.findViewWithTag("vanila_input_preview")
        value = root.findViewWithTag("vanila_input_height_value")
        value.setText(str(height) + " dp")
        size = self.api.dp(height)
        for index in range(row.getChildCount()):
            chip = row.getChildAt(index)
            params = chip.getLayoutParams()
            if params.height == size:
                continue
            params.height = size
            if index != 1:
                params.width = size
            chip.getBackground().setCornerRadius(size / 2.0)
            chip.setLayoutParams(params)

    def commit(self, height):
        if height == self.runtime.height:
            return
        self.api.set_setting(_HEIGHT_KEY, height)
        self.runtime.height = height
        for state in self.runtime.chats.values():
            state.update_height(height)


class _HeightHook(MethodHook):
    def __init__(self, runtime, touch):
        self.runtime = runtime
        self.touch = touch

    def after_hooked_method(self, param):
        if not self.runtime.active:
            return
        slider = param.thisObject
        if str(slider.getTag()) != _SLIDER_TAG:
            return
        page = self.runtime.height_page
        height = _height(_MIN_HEIGHT + slider.getProgress())
        try:
            page.render(slider.getParent(), height)
            # Save at the end of a drag. Keyboard and accessibility
            # changes are already discrete operations.
            if not self.touch or param.args[0].getActionMasked() in (1, 3):
                page.commit(height)
        except Exception as exc:
            self.runtime.log("регулировка высоты", exc)


class _Composer:
    def __init__(self, owner, chat, enter, field, host):
        self.owner = owner
        self.api = owner.api
        self.chat = chat
        self.enter = enter
        self.field = field
        self.host = host
        self.attach = enter.getAttachButton()
        self.emoji = self.api.get_field(enter, "emojiButton")
        self.mic = self.api.get_field(enter, "audioVideoButtonContainer")
        self.send = enter.getSendButtonInternal()
        self.send_icon_override = None
        self.mic_icon = self.api.get_field(enter, "audioVideoSendButton")
        self.action_slot = self.api.get_field(enter, "sendButtonContainer")
        self.factory = self.api.get_field(chat, "glassBackgroundDrawableFactory")
        self.engine = self.api.get_field(self.factory, "engine")
        self.provider = self.api.get_field(chat, "blurredBackgroundColorProvider")
        self.surfaces = []
        self.base_size = self.api.dp(_DEFAULT_HEIGHT)
        self.size = self.api.dp(owner.height)
        self.gap = self.api.dp(6)
        self.padding = self.api.dp(2)
        self.stock_padding = self.api.ui_class("android.graphics.Rect")()
        self.offset = self.size + self.gap
        self.min_width = self.api.dp(224)
        self.text_inset = self.api.dp(12)
        self.slot = self.api.dp(48)
        self.emoji_width = self.api.dp(40)
        self.bot_width = self.api.dp(38)
        self.menu_inset = self.api.dp(6)
        self.menu_gap = self.api.dp(5)
        self.left_gravity = 83  # Gravity.BOTTOM | Gravity.LEFT
        self.right_gravity = 85  # Gravity.BOTTOM | Gravity.RIGHT
        self.menu = None
        self.checking_menu = 0
        self.menu_width = 0
        self.edit_offset = None
        self.emoji_padding = None
        self.laid_out = False
        self.measured = False
        self.editor_header = False
        self.requested_split = None
        self.measuring = False
        self.progress_from = 0.0
        self.progress_target = 0.0
        self.progress_start = 0
        self.has_drawn = False
        self.attach_in_input = False
        self.original_min_height = self.field.getMinimumHeight()
        self.saved = {}
        self.failed = False

    def enable(self):
        if self.factory is None or self.provider is None or self.engine is None:
            return False
        try:
            for index in range(3):
                drawable = self.factory.create(self.host, self.provider)
                if drawable is None:
                    raise RuntimeError("Не удалось создать стеклянный фон")
                self.surfaces.append(drawable)
                if index == 0:
                    drawable.setRadius(float(max(self.api.dp(24), self.size / 2.0)))
                else:
                    drawable.setPadding(self.padding)
                    drawable.setRadius(self.size / 2.0)
            return True
        except Exception:
            self.close()
            raise

    def close(self):
        self.failed = True
        self.update_send_icon("exteragram")
        self.restore_menu_offset()
        self.set_emoji_padding(False)
        self.apply_min_height(False)
        self.owner.remove_menu(self)
        self.restore_attach()
        if self.mic is not None:
            self.mic.invalidate()
        if self.mic_icon is not None:
            self.mic_icon.invalidate()
        for key in list(self.saved):
            self.restore_layout(key)
        for drawable in self.surfaces:
            try:
                self.engine.unregisterDrawable(drawable)
            except Exception as exc:
                self.owner.log("unregister glass", exc)
        self.surfaces.clear()
        self.redraw()

    def redraw(self):
        self.enter.requestLayout()
        self.field.requestLayout()
        self.host.invalidate()

    def update_send_icon(self, style):
        if style != "telegram":
            if self.send_icon_override is not None:
                original, plane = self.send_icon_override
                if self.send.resId == plane:
                    self.send.setResourceId(original)
                self.send_icon_override = None
            return
        if self.send is None or self.send_icon_override is not None:
            return
        context = self.send.getContext()
        resources = context.getResources()
        package = context.getPackageName()
        original = resources.getIdentifier("send_extera_24", "drawable", package)
        plane = resources.getIdentifier("send_plane_24", "drawable", package)
        # Change only the regular send icon. Scheduled messages have their
        # own icon, and setResourceId keeps the native drawing and tinting.
        if original and plane and self.send.resId == original:
            self.send.setResourceId(plane)
            self.send_icon_override = (original, plane)

    def update_height(self, height):
        self.size = self.api.dp(height)
        self.offset = self.size + self.gap
        if self.surfaces:
            self.surfaces[0].setRadius(float(max(self.api.dp(24), self.size / 2.0)))
            for surface in self.surfaces[1:]:
                surface.setRadius(self.size / 2.0)
        self.redraw()

    def apply_min_height(self, split):
        minimum = self.original_min_height
        if split and self.size > self.base_size:
            minimum = max(minimum, self.slot + self.size - self.base_size)
        if self.field.getMinimumHeight() != minimum:
            self.field.setMinimumHeight(minimum)

    def field_width(self, enter_width):
        return enter_width - self.field.getLayoutParams().rightMargin - self.size + self.base_size

    def allows_split(self, width):
        if (self.failed or width < self.min_width or self.field.getLayoutDirection() != 0
                or not _visible(self.enter) or not _visible(self.emoji) or not _visible(self.attach)
                or self.enter.isEditingMessage() or self.enter.isRecordingAudioVideo()
                or self.chat.isInPreviewMode()):
            return False
        if self.api.get_field(self.enter, "recordInterfaceState"):
            return False
        for name in ("recordedAudioPanel", "senderSelectView", "botWebViewButton",
                     "slowModeButton", "doneButton", "suggestButton", "richDraftPreview"):
            if _visible(self.api.get_field(self.enter, name)):
                return False
        return width - self.send_extra() >= self.min_width

    def send_extra(self):
        if not _visible(self.send):
            return 0
        # Reserve the final label width for measurement. The glass follows
        # the width and alpha that SendButton actually animates in draw().
        return max(0, int(self.send.width()) - self.api.dp(12) - self.base_size)

    def action_width(self):
        if not _visible(self.send):
            return self.size
        rect = self.api.get_field(self.send, "backgroundRect")
        if rect is None or rect.isEmpty():
            return self.size
        extra = max(0.0, rect.width() - self.api.dp(40))
        return self.size + round(extra * self.send.getAlpha())

    def use_outline(self):
        return self.laid_out and not self.failed and not self.enter.isRecordingAudioVideo() and (
            not self.api.get_field(self.enter, "recordInterfaceState"))

    def restore_attach(self):
        # exteraGram moves the paperclip into the header in private chats.
        # Let its own setter restore this when leaving the extension.
        if (not self.attach_in_input or self.owner.side_buttons is None
                or self.enter.isRecordingAudioVideo() or self.api.get_field(self.enter, "recordInterfaceState")):
            return
        self.attach_in_input = False
        native = self.owner.side_buttons.get(self.enter)
        side = self.api.get_field(self.chat, "sideControlsButtonsLayout")
        if native is None and side is not None:
            self.owner.side_buttons.set(self.enter, side)
            try:
                self.enter.setSideButtonsForAttach(None)
            finally:
                self.owner.side_buttons.set(self.enter, native)

    def set_emoji_padding(self, split):
        emoji = self.emoji
        if emoji is None:
            return
        value = (emoji.getPaddingLeft(), emoji.getPaddingTop(),
                 emoji.getPaddingRight(), emoji.getPaddingBottom())
        padding = self.api.dp(5)
        desired = (padding,) * 4
        if split:
            if self.emoji_padding is None or value != desired:
                self.emoji_padding = value
            if value != desired:
                emoji.setPadding(*desired)
        elif self.emoji_padding is not None:
            if value == desired:
                emoji.setPadding(*self.emoji_padding)
            self.emoji_padding = None

    def keep_open_label(self, menu):
        if (self.failed or not _visible(menu) or not self.api.get_field(menu, "isWebView")
                or self.enter.isEditingMessage() or self.enter.isRecordingAudioVideo()):
            return False
        edit = self.api.get_field(self.enter, "messageEditText")
        if edit is not None and edit.length() > 0:
            return False
        width = self.field.getWidth()
        if not width:
            width = self.host.getWidth() - self.slot - self.api.dp(14)
        left_label = float(self.api.get_field(menu, "menuTextWidth") or 0)
        menu_width = self.api.dp(44) + left_label
        if not left_label:
            menu_width = max(menu.getMeasuredWidth(), self.api.dp(90))
        bot = self.api.get_field(self.enter, "botButton")
        right = self.emoji_width + (self.bot_width if _visible(bot) else 0)
        return (width >= self.min_width and
                width - self.offset - menu_width - right - self.api.dp(16) >= self.api.dp(94))

    def sync_menu_offset(self):
        menu = self.menu
        edit = self.api.get_field(self.enter, "messageEditText")
        if not self.laid_out or not _visible(menu) or edit is None or not self.menu_width:
            self.restore_menu_offset()
            return
        # BotCommandsMenuView advances this value in dispatchDraw. Use
        # the same frame's easing for the text position and the pill.
        progress = float(self.api.get_field(menu, "expandProgress") or 0)
        expanded = bool(self.api.get_field(menu, "expanded"))
        step = 16 / 150.0
        progress = min(1.0, progress + step) if expanded else max(0.0, progress - step)
        if 0 < progress < 1:
            self.host.postInvalidateOnAnimation()
        label = float(self.api.get_field(menu, "menuTextWidth") or 0) + self.api.dp(4)
        visual = self.api.dp(40) + label * self.owner.ease.getInterpolation(progress)
        offset = visual - self.menu_width
        if abs(offset) < 1:
            self.restore_menu_offset()
            return
        x = edit.getTranslationX()
        native = self.edit_offset[1] if self.edit_offset and abs(x - self.edit_offset[2]) < 0.01 else x
        target = native + offset
        if abs(x - target) >= 0.01:
            edit.setTranslationX(target)
            self.edit_offset = (edit, native, target)

    def restore_menu_offset(self):
        if self.edit_offset is not None:
            edit, native, target = self.edit_offset
            if abs(edit.getTranslationX() - target) < 0.01:
                edit.setTranslationX(native)
            self.edit_offset = None

    def apply_upper_layout(self, operation):
        if not self.measured:
            return
        changes = []
        delta = self.size - self.base_size
        shift_x = delta // 2
        shift_y = max(0, shift_x)
        field_params = self.field.getLayoutParams()
        changes.append((field_params, "rightMargin", field_params.rightMargin + delta))
        for button in (self.action_slot, self.api.get_field(self.enter, "sendOutlineView")):
            if button is not None:
                params = button.getLayoutParams()
                changes += [
                    (params, "rightMargin", params.rightMargin + shift_x),
                    (params, "bottomMargin", params.bottomMargin + shift_y),
                ]
        for view_name, margin, extra in (
            ("aiButton", "leftMargin", self.offset),
            ("richButton", "rightMargin", self.offset + self.send_extra()),
        ):
            view = self.api.get_field(self.enter, view_name)
            if view is not None:
                params = view.getLayoutParams()
                changes.append((params, margin, getattr(params, margin) + extra))
        top = self.api.get_field(self.enter, "topView")
        if top is not None:
            params = top.getLayoutParams()
            changes.extend((
                (params, "leftMargin", params.leftMargin + self.offset),
                (params, "rightMargin", params.rightMargin + self.offset + self.send_extra()),
            ))
        self.change_layout(operation, changes)

    def wants_editor_header(self):
        return bool(self.api.get_field(self.enter, "shownAiButton")
                    or self.api.get_field(self.enter, "shownRichButton"))

    def apply_layout(self, operation, width_spec=None):
        if operation == "measure":
            self.measuring = True
            self.measured = self.measured and self.allows_split(int(width_spec) & 0x3fffffff)
            self.editor_header = self.measured and self.wants_editor_header()
            self.set_emoji_padding(self.measured)
            self.apply_min_height(self.measured)
        if not self.measured or operation in self.saved:
            return
        edit = self.api.get_field(self.enter, "messageEditText")
        if edit is None or edit.getParent() != self.field:
            return
        attach = self.attach.getLayoutParams()
        emoji = self.emoji.getLayoutParams()
        text = edit.getLayoutParams()
        menu = self.api.get_field(self.enter, "botCommandsMenuButton")
        menu_params = menu.getLayoutParams() if _visible(menu) and menu.getParent() == self.field else None
        if menu_params is not None and operation == "measure" and width_spec is not None:
            # setExpanded changes the native menu width. Measure it before
            # reserving the text slot, including the first keyboard frame.
            width = int(width_spec) & 0x3fffffff
            menu.measure(width - 0x80000000, 0x40000000 | self.api.dp(32))
        menu_width = menu.getMeasuredWidth() if menu_params is not None else 0
        if operation == "measure":
            self.menu_width = menu_width
        else:
            menu_width = self.menu_width
        bot = self.api.get_field(self.enter, "botButton")
        tools = self.api.get_field(self.enter, "attachLayout")
        emoji_margin = self.api.dp(3)
        has_tools = _visible(tools) and tools.getParent() == self.field
        has_bot = has_tools and _visible(bot) and bot.getParent() == tools
        extra = self.send_extra()
        tools_width = 0
        if has_tools:
            for i in range(tools.getChildCount()):
                child = tools.getChildAt(i)
                if _visible(child):
                    width = child.getLayoutParams().width
                    tools_width += self.bot_width if child == bot else (
                        width if width >= 0 else child.getMeasuredWidth())
        right = self.emoji_width + tools_width + self.api.dp(8) + extra
        delta = self.size - self.base_size
        shift_y = max(0, delta // 2)
        # Android still owns the row layout and dispatches touches to its real
        # children. Supply temporary margins only for this layout pass.
        changes = (
            (attach, "gravity", self.left_gravity),
            (attach, "leftMargin", 0),
            (attach, "width", attach.width + delta),
            (attach, "bottomMargin", attach.bottomMargin + shift_y),
            (emoji, "gravity", self.right_gravity),
            (emoji, "width", self.emoji_width),
            (emoji, "leftMargin", 0),
            (emoji, "rightMargin", emoji_margin + extra),
            (emoji, "bottomMargin", emoji.bottomMargin + shift_y),
            (text, "leftMargin", self.offset + (
                self.menu_inset + menu_width + self.menu_gap if menu_params is not None else self.text_inset
            )),
            (text, "rightMargin", right),
            (text, "bottomMargin", text.bottomMargin + shift_y),
            (text, "topMargin", text.topMargin + (delta - shift_y if delta > 0 else 0)
             + (self.api.dp(32) if self.editor_header else 0)),
        )
        if menu_params is not None:
            changes += (
                (menu_params, "leftMargin", self.offset + self.menu_inset),
                (menu_params, "bottomMargin", menu_params.bottomMargin + shift_y),
            )
        if has_tools:
            changes += ((tools.getLayoutParams(), "rightMargin",
                         self.emoji_width + emoji_margin + self.api.dp(2) + extra),
                        (tools.getLayoutParams(), "bottomMargin",
                         tools.getLayoutParams().bottomMargin + shift_y))
        if has_bot:
            changes += ((bot.getLayoutParams(), "width", self.bot_width),)
        self.change_layout(operation, changes)

    def change_layout(self, operation, changes):
        saved = []
        self.saved[operation] = saved
        for params, name, value in changes:
            saved.append((params, name, getattr(params, name)))
            setattr(params, name, value)

    def restore_layout(self, operation):
        saved = self.saved.pop(operation, None)
        if saved is not None:
            for params, name, value in reversed(saved):
                setattr(params, name, value)
        if operation == "measure":
            self.measuring = False
        elif operation == "layout":
            applied = saved is not None
            if self.laid_out != applied:
                self.laid_out = applied
                if not applied:
                    self.restore_menu_offset()
                elif self.attach.getAlpha() < 0.99 and hasattr(self.enter, "checkSendButton"):
                    self.enter.checkSendButton(False)
                if self.mic is not None:
                    self.mic.invalidate()
                if self.mic_icon is not None:
                    self.mic_icon.invalidate()

    def check_for_layout(self):
        if self.measuring:
            return
        target = self.allows_split(self.field_width(self.enter.getWidth()))
        if target != self.requested_split:
            self.requested_split = target
            if target != self.laid_out:
                self.redraw()
        if target and self.wants_editor_header() != self.editor_header and not self.field.isLayoutRequested():
            self.redraw()
        self.sync_menu_offset()

    def split_progress(self):
        now = self.owner.clock.currentAnimationTimeMillis()
        target = 1.0 if self.laid_out else 0.0
        elapsed = min(1.0, (now - self.progress_start) / 150.0)
        eased = self.owner.ease.getInterpolation(elapsed)
        current = self.progress_from + (self.progress_target - self.progress_from) * eased
        if not self.has_drawn:
            current = target
            self.progress_from = target
            self.progress_target = target
            self.has_drawn = True
        elif target != self.progress_target:
            self.progress_from = current
            self.progress_target = target
            self.progress_start = now
        if current != self.progress_target:
            self.host.postInvalidateOnAnimation()
        return current

    def shapes(self, stock):
        if self.failed or stock.getAlpha() == 0:
            return None
        progress = self.split_progress()
        if progress <= 0:
            return None
        field_pos = _position(self.field, self.host)
        button = self.action_slot or self.mic
        action_pos = _position(button, self.host)
        if field_pos is None or action_pos is None or button.getWidth() <= 0:
            return None

        bounds = stock.getBounds()
        stock.getPadding(self.stock_padding)
        inset = int(self.stock_padding.left)
        x1, y1 = bounds.left + inset, bounds.top + inset
        x2, y2 = bounds.right - inset, bounds.bottom - inset
        # Both caps use the bottom of the animated stock island. The
        # center grows with FactorAnimator and keeps the same bottom edge.
        compact = max(0, self.base_size - self.size)
        vertical_inset = self.padding + compact // 2
        top_inset = self.padding + compact - compact // 2
        bottom = y2 - vertical_inset
        top = bottom - self.size
        attach_x = _position(self.attach, self.host) if self.laid_out else None
        left_edge = max(x1, round((attach_x or field_pos)[0]) + self.padding)
        shift_x = (self.size - self.base_size) // 2 if self.laid_out and button == self.action_slot else 0
        right_edge = min(x2, round(action_pos[0]) + button.getWidth() + self.padding + shift_x)
        left = (left_edge, top, left_edge + self.size, bottom)
        right = (right_edge - self.action_width(), top, right_edge, bottom)
        if right[0] - left[2] < self.api.dp(100) or not (x1 < x2 and y1 < y2):
            return None

        center_left = round(x1 + (left[2] + self.gap - x1) * progress)
        center_right = round(x2 + (right[0] - self.gap - x2) * progress)
        center = (center_left - inset, round(y1 + top_inset * progress) - inset,
                  center_right + inset, round(y2 - vertical_inset * progress) + inset)
        return center, left, right, progress

    def draw(self, canvas, stock, geometry):
        center, left, right, progress = geometry
        alpha = stock.getAlpha()
        center_padding = int(self.stock_padding.left)
        surface = self.surfaces[0]
        padding = self.owner.padding_rect
        surface.getPadding(padding)
        if padding.left != center_padding:
            surface.setPadding(center_padding)
        for index, (drawable, rect) in enumerate(zip(self.surfaces, (center, left, right))):
            b = drawable.getBounds()
            if index:
                x1, y1, x2, y2 = rect
                pad = self.padding
                bounds = (x1 - pad, y1 - pad, x2 + pad, y2 + pad)
                visibility = self.attach.getAlpha() if index == 1 else 1.0
                draw_alpha = round(alpha * progress * visibility)
            else:
                bounds = rect
                draw_alpha = alpha
            if draw_alpha == 0:
                continue
            if (b.left, b.top, b.right, b.bottom) != bounds:
                drawable.setBounds(*bounds)
            if drawable.getAlpha() != draw_alpha:
                drawable.setAlpha(draw_alpha)
            drawable.draw(canvas)


class _Hook(MethodHook):
    def __init__(self, runtime, action):
        self.r = runtime
        self.action = action

    def before_hooked_method(self, param):
        r = self.r
        if not r.active:
            return
        action, view = self.action, param.thisObject
        try:
            if action == "destroy_chat":
                r.remove_chat(view)
            elif action == "destroy_enter":
                r.remove_enter(view)
            elif action == "measure_enter":
                state = r.enters.get(r.api.identity(view))
                if state is not None:
                    state.measured = state.allows_split(state.field_width(int(param.args[0]) & 0x3fffffff))
                    r.bind_menu(state)
                    if (state.measured and state.menu is not None and state.keep_open_label(state.menu)
                            and not r.api.get_field(state.menu, "expanded")):
                        state.menu.setExpanded(True, True)
                    state.apply_upper_layout(action)
            elif action == "layout_enter":
                state = r.enters.get(r.api.identity(view))
                if state is not None:
                    state.apply_upper_layout(action)
            elif action in ("measure", "layout"):
                state = r.fields.get(r.api.identity(view))
                if state is not None:
                    state.apply_layout(action, param.args[0] if action == "measure" else None)
            elif action == "field_child":
                state = r.fields.get(r.api.identity(view))
                if state is not None and state.edit_offset is not None:
                    child, native, x = state.edit_offset
                    if param.args[1] == child and x > native:
                        canvas = param.args[0]
                        param.setObjectExtra(_CANVAS, canvas.save())
                        canvas.clipRect(0, 0, child.getRight() + round(native), view.getHeight())
            elif action == "host_draw":
                state = r.hosts.get(r.api.identity(view))
                if state is not None:
                    state.check_for_layout()
                    r.host_stack.append(state)
                    param.setObjectExtra(_DRAW, True)
            elif action == "glass_draw" and r.host_stack:
                state = r.host_stack[-1]
                if view == r.api.get_field(state.host, "blurredBackgroundDrawable"):
                    geometry = state.shapes(view)
                    if geometry is not None:
                        state.draw(param.args[0], view, geometry)
                        param.setResult(None)
            elif action == "bot_menu_check":
                state = r.enters.get(r.api.identity(view))
                if state is not None and state.laid_out:
                    r.bind_menu(state)
                    state.checking_menu += 1
                    param.setObjectExtra(_DRAW, True)
            elif action == "bot_menu_slide":
                state = r.enters.get(r.api.identity(view))
                if state is not None and state.checking_menu and state.menu is not None:
                    # The original move uses separate easing. While the
                    # three-piece layout is active we follow expandProgress.
                    param.setResult(None)
            elif action == "bot_menu_toggle" and not bool(param.args[0]):
                state = r.bot_menus.get(r.api.identity(view))
                if state is not None and state.laid_out and state.keep_open_label(view):
                    param.args[0] = True
            elif action == "check_send":
                state = r.enters.get(r.api.identity(view))
                if (state is not None and r.side_buttons is not None and state.laid_out
                        and state.allows_split(state.field.getWidth())
                        and r.side_buttons.get(view) is None):
                    side = r.api.get_field(state.chat, "sideControlsButtonsLayout")
                    if side is not None:
                        # The native side-controls path already supports
                        # keeping the real attachment button in the input.
                        r.side_buttons.set(view, side)
                        state.attach_in_input = True
                        param.setObjectExtra(_DRAW, True)
            elif action == "caption_attach":
                state = r.enters.get(r.api.identity(view))
                if state is not None and state.laid_out and state.allows_split(state.field.getWidth()):
                    # Caption collision is checked on the right in exteraGram.
                    # The paperclip here has its own slot on the left.
                    param.setResult(False)
            elif action == "position_attach":
                state = r.enters.get(r.api.identity(view))
                if state is not None and state.laid_out and not view.isRecordingAudioVideo():
                    # The stock adjustment reserves space for the paid
                    # send label next to the old right-hand paperclip.
                    x = float(r.api.get_field(view, "attachLayoutPaddingTranslationX") or 0)
                    x += float(r.api.get_field(view, "attachLayoutTranslationX") or 0)
                    state.attach.setTranslationX(x)
                    param.setResult(None)
            elif action == "mic_draw" or action == "mic_icon_draw":
                index = r.mics if action == "mic_draw" else r.mic_icons
                state = index.get(r.api.identity(view))
                if state is None or not state.use_outline():
                    return
                # Mic container and glyph can be recorded independently by
                # Android. Select the native outline in either draw pass,
                # then restore the permission flag before returning.
                if not r.mic_flag.getBoolean(state.enter):
                    param.setObjectExtra(_DRAW, True)
                    r.mic_flag.setBoolean(state.enter, True)
        except Exception as exc:
            r.log(action, exc)

    def after_hooked_method(self, param):
        r = self.r
        action, view = self.action, param.thisObject
        try:
            if action == "host_draw" and param.getObjectExtra(_DRAW):
                r.host_stack.pop()
            elif action in ("mic_draw", "mic_icon_draw"):
                index = r.mics if action == "mic_draw" else r.mic_icons
                state = index.get(r.api.identity(view))
                if state is not None and param.getObjectExtra(_DRAW):
                    r.mic_flag.setBoolean(state.enter, False)
            elif action == "field_child":
                saved = param.getObjectExtra(_CANVAS)
                if saved is not None:
                    param.args[0].restoreToCount(int(saved))
            elif action == "check_send" and param.getObjectExtra(_DRAW):
                r.side_buttons.set(view, None)
            elif action == "bot_menu_check" and param.getObjectExtra(_DRAW):
                state = r.enters.get(r.api.identity(view))
                if state is not None:
                    state.checking_menu -= 1
            elif action in ("measure", "layout", "measure_enter", "layout_enter"):
                index = r.fields if action in ("measure", "layout") else r.enters
                state = index.get(r.api.identity(view))
                if state is not None:
                    state.restore_layout(action)
            elif r.active and action in ("create_chat", "resume_chat") and not param.hasThrowable():
                r.attach(view)
            elif r.active and action == "theme":
                state = r.hosts.get(r.api.identity(view))
                if state is not None:
                    for drawable in state.surfaces:
                        drawable.updateColors()
        except Exception as exc:
            r.log(action, exc)


class _Runtime:
    def __init__(self, api):
        self.api = api
        self.height = _height(api.get_setting(_HEIGHT_KEY, _DEFAULT_HEIGHT))
        self.height_page = _HeightPage(self)
        self.send_icon = api.get_setting(_SEND_ICON_KEY, "exteragram")
        self.active = False
        self.enters = {}
        self.fields = {}
        self.hosts = {}
        self.chats = {}
        self.field_classes = set()
        self.mic_classes = set()
        self.mics = {}
        self.mic_icons = {}
        self.bot_menus = {}
        self.menu_check = None
        self.host_stack = []
        self.padding_rect = api.ui_class("android.graphics.Rect")()
        self.clock = api.ui_class("android.view.animation.AnimationUtils")
        self.ease = api.ui_class("org.telegram.ui.Components.CubicBezierInterpolator").DEFAULT
        self.side_buttons = None
        self.reported = set()

    def log(self, name, exc):
        if name not in self.reported:
            self.reported.add(name)
            self.api.log("Vanila iOS Input " + name + ": " + str(exc))

    def hook(self, clazz, name, count, action):
        if self.api.hook_method(_method(clazz, name, count), _Hook(self, action)) is None:
            raise RuntimeError("Хук недоступен: " + name)

    def change_send_icon(self, key, style):
        if key == _SEND_ICON_KEY and style in ("exteragram", "telegram"):
            for state in self.chats.values():
                state.update_send_icon(style)
            self.send_icon = style

    def bind_menu(self, state):
        menu = self.api.get_field(state.enter, "botCommandsMenuButton")
        if menu == state.menu:
            return
        if state.menu is not None:
            self.bot_menus.pop(self.api.identity(state.menu), None)
        state.menu = menu
        if menu is not None:
            self.bot_menus[self.api.identity(menu)] = state

    def remove_menu(self, state):
        if state.menu is not None:
            self.bot_menus.pop(self.api.identity(state.menu), None)
            state.menu = None
            if self.menu_check is not None:
                try:
                    self.menu_check.invoke(state.enter)
                except Exception as exc:
                    self.log("restore bot menu", exc)

    def start(self):
        find = self.api.find_class
        self.chat_class = find("org.telegram.ui.ChatActivity").getClass()
        enter = find("org.telegram.ui.Components.ChatActivityEnterView").getClass()
        try:
            self.mic_flag = enter.getDeclaredField("audioVideoButtonContainerForbidden")
            self.mic_flag.setAccessible(True)
        except Exception as exc:
            self.log("mic outline", exc)
            self.mic_flag = None
        self.side_buttons = enter.getDeclaredField("sideButtons")
        self.side_buttons.setAccessible(True)
        host = find("org.telegram.ui.Components.chat.ChatInputViewsContainer").getClass()
        glass = find("org.telegram.ui.Components.blur3.drawable.BlurredBackgroundDrawable").getClass()

        for clazz, name, count, action in (
            (self.chat_class, "createView", 1, "create_chat"),
            (self.chat_class, "onResume", 0, "resume_chat"),
            (self.chat_class, "onFragmentDestroy", 0, "destroy_chat"),
            (enter, "onMeasure", 2, "measure_enter"),
            (enter, "onLayout", 5, "layout_enter"),
            (enter, "onDestroy", 0, "destroy_enter"),
            (enter, "checkSendButton", 1, "check_send"),
            (enter, "isCaptionNearAttach", 0, "caption_attach"),
            (enter, "updateAttachButtonTranslationX", 0, "position_attach"),
            (host, "dispatchDraw", 1, "host_draw"),
            (host, "updateColors", 0, "theme"),
            (glass, "draw", 1, "glass_draw"),
        ):
            self.hook(clazz, name, count, action)
        try:
            bot_menu = find("org.telegram.ui.bots.BotCommandsMenuView").getClass()
            self.hook(bot_menu, "setExpanded", 2, "bot_menu_toggle")
            self.hook(enter, "checkBotMenu", 0, "bot_menu_check")
            self.hook(enter, "beginDelayedTransition", 0, "bot_menu_slide")
            self.menu_check = _method(enter, "checkBotMenu", 0)
        except Exception as exc:
            self.log("bot menu", exc)
        seekbar = find("android.widget.AbsSeekBar").getClass()
        view = find("android.view.View").getClass()
        for clazz, name, count in (
            (seekbar, "onTouchEvent", 1),
            (seekbar, "onKeyDown", 2),
            (view, "performAccessibilityAction", 2),
        ):
            method = _method(clazz, name, count)
            if self.api.hook_method(method, _HeightHook(self, name == "onTouchEvent")) is None:
                raise RuntimeError("Недоступен ползунок высоты: " + name)
        self.api.register_native_ui("Высота панели", self.height_page.create, "appearance")
        self.api.register_ui("Значок отправки", {
            "type": "card",
            "children": [{
                "type": "segments",
                "key": _SEND_ICON_KEY,
                "default": "exteragram",
                "options": [
                    {"value": "exteragram", "text": "exteraGram"},
                    {"value": "telegram", "text": "Telegram"},
                ],
            }],
        }, self.change_send_icon, "send_icon")
        self.active = True
        try:
            self.attach(self.api.get_last_fragment())
        except Exception as exc:
            self.log("current chat", exc)

    def attach(self, chat):
        if chat is None or not self.chat_class.isInstance(chat):
            return
        enter = chat.getChatActivityEnterView()
        if enter is None or not hasattr(enter, "getSendButtonInternal"):
            return
        previous = self.chats.get(self.api.identity(chat))
        if previous is not None and previous.enter == enter:
            return
        self.remove_chat(chat)
        field = self.api.get_field(enter, "messageEditTextContainer")
        host = self.api.get_field(chat, "chatInputViewsContainer")
        if field is None or host is None:
            return

        clazz = field.getClass()
        class_name = str(clazz.getName())
        if class_name not in self.field_classes:
            self.hook(clazz, "onMeasure", 2, "measure")
            self.hook(clazz, "onLayout", 5, "layout")
            self.hook(clazz, "drawChild", 3, "field_child")
            self.field_classes.add(class_name)

        state = _Composer(self, chat, enter, field, host)
        if not state.enable():
            return
        if self.mic_flag is not None and state.mic is not None and state.mic_icon is not None:
            try:
                for view, name, action in ((state.mic_icon, "draw", "mic_icon_draw"),
                                           (state.mic, "dispatchDraw", "mic_draw")):
                    clazz = view.getClass()
                    key = str(clazz.getName())
                    if key not in self.mic_classes:
                        self.hook(clazz, name, 1, action)
                        self.mic_classes.add(key)
                self.mics[self.api.identity(state.mic)] = state
                self.mic_icons[self.api.identity(state.mic_icon)] = state
            except Exception as exc:
                self.log("mic renderer", exc)
        self.chats[self.api.identity(chat)] = state
        self.enters[self.api.identity(enter)] = state
        self.fields[self.api.identity(field)] = state
        self.hosts[self.api.identity(host)] = state
        state.update_send_icon(self.send_icon)
        state.redraw()

    def remove_enter(self, enter):
        state = self.enters.get(self.api.identity(enter))
        if state is not None:
            self.remove_chat(state.chat)

    def remove_chat(self, chat):
        state = self.chats.pop(self.api.identity(chat), None)
        if state is None:
            return
        for handles, view in ((self.enters, state.enter), (self.fields, state.field), (self.hosts, state.host)):
            handles.pop(self.api.identity(view), None)
        if state.mic is not None:
            self.mics.pop(self.api.identity(state.mic), None)
        if state.mic_icon is not None:
            self.mic_icons.pop(self.api.identity(state.mic_icon), None)
        state.close()

    def stop(self):
        self.active = False
        for state in list(self.chats.values()):
            try:
                self.remove_chat(state.chat)
            except Exception as exc:
                self.log("cleanup", exc)


def on_load(api):
    global _runtime
    _runtime = _Runtime(api)
    _runtime.start()


def on_unload(api):
    global _runtime
    if _runtime is not None:
        _runtime.stop()
        _runtime = None
