# SPDX-License-Identifier: GPL-3.0-or-later
# Adapts the message-menu entry and layout in arsLan4k1390/Cherrygram,
# commit 1e1d11303c954ef614f47fcc3fc78d92d5e438d8, ChatActivity.java.
# Uses exteraGram's own menu, scrim, reaction picker and ButtonBounce.
GLASSIFY_EXTENSION = {
    "id": "ios_message_menu",
    "name": "iOS Message Menu",
    "version": "1.0",
    "api": 5,
    "min_glassify": "0.6.0",
    "min_exteragram": "13.2.2",
    "description": "Меню по удержанию в стиле iOS, пружина сообщения и карточка с реакциями.",
    "detail_layout": "sections",
    "avatar_emoji_id": "5289599503194661657",
}

_runtime = None
_TAP = "ios_message_menu_tap"
_HOLD = "ios_message_menu_hold"
_REQUEST = "ios_message_menu_request"
_CANVAS = "ios_message_menu_canvas"
_OPEN_MODE = "open_mode"


def _clamp(value, lower, upper):
    return max(lower, min(upper, value))


def _truth(value):
    return bool(value.booleanValue()) if hasattr(value, "booleanValue") else bool(value)


def _popup_position(bubble, viewport, panel_width, panel_height, inset_left,
                    inset_right, original, outgoing, gap):
    left, top, right, bottom = viewport
    if panel_width <= 0 or panel_height <= 0:
        return original
    if right - left < panel_width + gap * 2:
        x = original[0]
    else:
        x = bubble[2] - panel_width + inset_right if outgoing else bubble[0] - inset_left
        x = _clamp(x, left + gap, right - gap - panel_width)
    if top <= bubble[1] < bubble[3] <= bottom:
        below = bubble[3] + gap
        above = bubble[1] - gap - panel_height
        if below + panel_height <= bottom - gap:
            return x, below
        if above >= top + gap:
            return x, above
    return x, original[1]


class _Press:
    def __init__(self, runtime, state, cell, message):
        self.runtime = runtime
        self.state = state
        self.cell = cell
        self.message = message
        self.bounce = runtime.bounce_class(cell)
        self.pressed = False

    def update(self, pressed):
        if pressed == self.pressed:
            return
        self.pressed = pressed
        self.bounce.setPressed(pressed)
        self.state.list_view.invalidate()
        if not pressed:
            self.runtime.api.schedule(self.expire, 380)

    def expire(self):
        key = self.runtime.key(self.cell)
        if not self.pressed and self.runtime.presses.get(key) is self:
            self.runtime.presses.pop(key, None)
            self.cell.invalidate()
            self.state.list_view.invalidate()

    def draw(self, param):
        if self.cell.getMessageObject() != self.message:
            self.runtime.presses.pop(self.runtime.key(self.cell), None)
            return
        scale = float(self.bounce.getScale(0.05))
        if abs(scale - 1.0) < 0.0001:
            return
        x = (self.cell.getBackgroundDrawableLeft() + self.cell.getBackgroundDrawableRight()) / 2.0
        y = (self.cell.getBackgroundDrawableTop() + self.cell.getBackgroundDrawableBottom()) / 2.0
        canvas = param.args[0]
        param.setObjectExtra(_CANVAS, canvas.save())
        canvas.scale(scale, scale, x, y)
        # Outgoing gradients can be drawn by the list itself.
        self.state.list_view.postInvalidateOnAnimation()


class _ChatMenu:
    def __init__(self, runtime, chat, list_view):
        self.runtime, self.chat, self.list_view = runtime, chat, list_view
        self.request = None
        self.tap_view = None
        self.hold_view = None

    def regular_message(self, cell):
        r = self.runtime
        if cell is None or not r.cell_class.isInstance(cell) or cell.getParent() != self.list_view:
            return None
        if (self.chat.isInPreviewMode() or self.chat.isReport() or self.chat.hasTextSelection()
                or self.chat.isTryingTextSelection() or _truth(r.field(self.chat, "isInsideContainer"))
                or self.chat.isSecretChat()):
            return None
        bar = self.chat.getActionBar()
        if bar is None or bar.isActionModeShowed():
            return None
        if hasattr(cell, "isWidgetPress") and cell.isWidgetPress():
            return None
        message = cell.getMessageObject()
        if (message is None or message.getId() <= 0 or message.isEphemeral()
                or message.isSecretMedia() or message.isSponsored()
                or r.field(message, "type") == r.joined_channel):
            return None
        return message

    def begin_menu(self, param):
        args = param.args
        cell = args[0]
        message = self.regular_message(cell)
        if message is None or _truth(args[7]):
            return
        long_press = _truth(args[6]) or self.hold_view == cell
        if not long_press and self.tap_view == cell and self.runtime.hold_only:
            param.setResult(False)
            return
        self.request = {"cell": cell, "message": message, "long_press": long_press}
        param.setObjectExtra(_REQUEST, True)
        if long_press:
            # Reuse the same native single-message menu as Cherrygram, with
            # the original permissions, options, group and reaction handlers.
            pressed = args[6] if _truth(args[6]) else args[5]
            args[1], args[6] = pressed, pressed

    def end_menu(self, param):
        if not param.getObjectExtra(_REQUEST):
            return
        if param.hasThrowable() or not _truth(param.getResult()):
            self.request = None
        elif self.request is not None:
            popup = self.runtime.field(self.chat, "scrimPopupWindow")
            self.request["popup"] = popup
            if popup is None:
                self.request = None

    def show_menu(self, param):
        request = self.request
        popup = param.thisObject
        if request is None or self.runtime.field(self.chat, "scrimPopupWindow") != popup:
            return
        cell = request["cell"]
        if cell.getParent() != self.list_view or cell.getMessageObject() != request["message"]:
            self.request = None
            return
        root = popup.getContentView()
        if root is None or not self.runtime.root_class.isInstance(root):
            return
        panel = self.runtime.field(root, "popupWindowLayout")
        if panel is None:
            return
        request["popup"] = popup
        request.pop("position", None)
        if popup.isShowing():
            return
        if not request.get("styled"):
            self.style_panel(panel)
            request["styled"] = True
        if not self.chat.isKeyboardVisible() and not _truth(self.runtime.field(self.chat, "inBubbleMode")):
            original = (int(param.args[2]), int(param.args[3]))
            position = self.position_menu(original, cell, request["message"], root, panel)
            if position is not None and position != original:
                request["position"] = position

    def finish_show_menu(self, param):
        request = self.request
        popup = param.thisObject
        if request is None or request.get("popup") != popup:
            return
        position = request.pop("position", None)
        if position is not None and not param.hasThrowable() and popup.isShowing():
            # Calling the typed Java overload preserves primitive int
            # coordinates. Writes to the hook's Object[] box Python ints as Long.
            popup.update(position[0], position[1], -1, -1)

    def style_panel(self, panel):
        r = self.runtime
        background = panel.getBackgroundDrawable()
        if background is not None and hasattr(background, "setRadius"):
            background.setRadius(float(r.dp(22)))
        elif background is not None:
            # Keep the original drawable padding used by the scrim panel's
            # clipping, separators and submenu measurement.
            padding = panel.getPadding()
            fill = r.gradient_class()
            fill.setColor(panel.getBackgroundColor())
            fill.setCornerRadius(float(r.dp(22)))
            panel.setBackground(r.inset_class(fill, padding.left, padding.top,
                                               padding.right, padding.bottom))
        rtl = self.runtime.locale.isRTL
        rows = [panel.getItemAt(i) for i in range(panel.getItemsCount())]
        for row in rows:
            if not r.row_class.isInstance(row):
                continue
            row.setSelectorOverride(18, 3, 0)
            self.move_icon(row, bool(rtl))
        panel.requestLayout()

    def move_icon(self, row, rtl):
        icon = row.getImageView()
        title = row.getTextView()
        r = self.runtime
        # Accessory rows already reserve a particular side for checkmarks,
        # avatars or submenu arrows. Preserve their native arrangement.
        if (icon is None or title is None or icon.getVisibility() != 0
                or any(r.field(row, key) is not None for key in
                       ("checkView", "rightIcon", "backupImageView"))):
            return
        params = icon.getLayoutParams()
        params.gravity = (params.gravity & ~7) | (3 if rtl else 5)
        icon.setLayoutParams(params)
        for label in (title, r.field(row, "subtextView")):
            if label is None:
                continue
            start = label.getPaddingLeft()
            end = label.getPaddingRight()
            reserve = max(start, end, r.dp(34))
            label.setPadding(reserve if rtl else 0, label.getPaddingTop(),
                             0 if rtl else reserve, label.getPaddingBottom())

    def position_menu(self, original, cell, message, root, panel):
        r = self.runtime
        config = r.ui("android.view.View$MeasureSpec")
        frame = r.rect_class()
        cell.getWindowVisibleDisplayFrame(frame)
        if frame.width() <= 0 or frame.height() <= 0:
            return
        # The visible frame is in screen coordinates. Popup offsets and the
        # bubble bounds below are both relative to the chat window.
        point = r.android_utilities.pointTmp2
        cell.getLocationOnScreen(point)
        screen_x, screen_y = int(point[0]), int(point[1])
        cell.getLocationInWindow(point)
        x0, y0 = int(point[0]), int(point[1])
        dx, dy = screen_x - x0, screen_y - y0
        viewport = (frame.left - dx, frame.top - dy, frame.right - dx, frame.bottom - dy)
        bubble = (
            x0 + cell.getBackgroundDrawableLeft(),
            y0 + cell.getPaddingTop() + cell.getBackgroundDrawableTop(),
            x0 + cell.getBackgroundDrawableRight(),
            y0 + cell.getPaddingTop() + cell.getBackgroundDrawableBottom(),
        )
        # Use the stock constraints when a long menu needs scrolling.
        # Remeasure rows after changing their icon insets.
        root.measure(config.makeMeasureSpec(frame.width(), config.AT_MOST),
                     config.makeMeasureSpec(frame.height(), config.AT_MOST))
        style = panel.getLayoutParams()
        inset = panel.getPadding()
        width = root.getMeasuredWidth()
        inset_from_left = root.getPaddingLeft() + style.leftMargin + round(panel.getTranslationX())
        inset_from_right = width - inset_from_left - panel.getMeasuredWidth()
        x, y = _popup_position(bubble, viewport, width, root.getMeasuredHeight(),
                               inset_from_left + inset.left, inset_from_right + inset.right,
                               original, message.isOutOwner(), r.dp(6))
        split_y = self.place_message_between(root, panel, bubble, viewport, config)
        if split_y is not None:
            y = split_y
        return int(x), int(y)

    def place_message_between(self, root, panel, bubble, viewport, spec):
        r = self.runtime
        reactions = r.field(root, "reactionsLayout")
        if (reactions is None or reactions.getVisibility() != 0
                or reactions.getItemsCount() <= 0 or reactions.getParent() != root):
            return None
        if root.getChildCount() < 2 or root.getChildAt(0) != reactions or root.getChildAt(1) != panel:
            return None
        _, message_top, _, message_bottom = bubble
        left, top, right, bottom = viewport
        gap = r.dp(6)
        if not top <= message_top < message_bottom <= bottom:
            return None
        reaction_params = reactions.getLayoutParams()
        reaction_height = (root.getPaddingTop() + reaction_params.topMargin
                           + reactions.getMeasuredHeight() + reaction_params.bottomMargin)
        y = message_top - reaction_height - gap
        space = message_bottom - message_top + 2 * gap
        height = root.getMeasuredHeight() + space
        if y < top + gap or y + height > bottom - gap:
            return None
        # The native scrim draws the focused message behind this transparent
        # gap. The popup owns only its original reaction and action views.
        spacer = r.view_class(root.getContext())
        spacer.setImportantForAccessibility(2)
        root.addView(spacer, 1, r.linear_params(1, space))
        previous_limit = int(r.field(root, "maxHeight") or 0)
        width_spec = spec.makeMeasureSpec(right - left, spec.AT_MOST)
        height_spec = spec.makeMeasureSpec(bottom - top, spec.AT_MOST)
        inserted = False
        try:
            root.setMaxHeight(bottom - y - gap)
            root.measure(width_spec, height_spec)
            inserted = (y + root.getMeasuredHeight() <= bottom - gap
                        and spacer.getMeasuredHeight() == space)
            return y if inserted else None
        finally:
            if not inserted:
                root.removeView(spacer)
                root.setMaxHeight(previous_limit)
                root.measure(width_spec, height_spec)


class _Hook(MethodHook):
    def __init__(self, runtime, action):
        self.r, self.action = runtime, action

    def before_hooked_method(self, param):
        r, action, obj = self.r, self.action, param.thisObject
        if not r.active:
            return
        try:
            if action == "menu":
                state = r.chats.get(r.key(obj))
                if state is not None:
                    state.begin_menu(param)
            elif action == "select":
                state = r.chats.get(r.key(obj))
                request = state.request if state is not None else None
                if (request is not None and request["long_press"] and request.get("popup") is not None
                        and r.field(obj, "scrimPopupWindow") == request["popup"]
                        and state.hold_view == request["cell"]
                        and int(state.list_view.getChildAdapterPosition(request["cell"])) == int(param.args[0])):
                    param.setResult(None)
            elif action in ("tap", "hold"):
                state = r.lists.get(r.key(param.args[0].getParent()))
                if state is not None:
                    param.setObjectExtra(_TAP if action == "tap" else _HOLD, state.list_view)
                    if action == "tap":
                        state.tap_view = param.args[0]
                    else:
                        state.hold_view = param.args[0]
            elif action == "popup":
                state = r.lists.get(r.key(param.args[0]))
                if state is not None:
                    state.show_menu(param)
            elif action == "dim":
                state = r.chats.get(r.key(obj))
                request = state.request if state is not None else None
                if (request is not None and request["cell"] == param.args[0]
                        and _truth(param.args[2]) and r.blur_focus
                        and r.field(obj, "scrimPopupWindow") is not None):
                    param.args[1] = param.args[2]
            elif action == "press":
                state = r.lists.get(r.key(obj))
                if state is not None:
                    r.press(state, param)
            elif action in ("cell_draw", "bubble_draw"):
                # The second hook is only for a gradient painted outside the
                # cell. Its internal copy is already under the cell transform.
                press = r.presses.get(r.key(obj))
                if press is not None and (action == "cell_draw" or _truth(param.args[1])):
                    press.draw(param)
            elif action == "destroy":
                r.detach(obj)
        except Exception as exc:
            r.log(action, exc)

    def after_hooked_method(self, param):
        r, action, obj = self.r, self.action, param.thisObject
        try:
            if action in ("cell_draw", "bubble_draw"):
                saved = param.getObjectExtra(_CANVAS)
                if saved is not None:
                    param.args[0].restoreToCount(int(saved))
            elif action in ("tap", "hold"):
                owner = param.getObjectExtra(_TAP if action == "tap" else _HOLD)
                state = r.lists.get(r.key(owner)) if owner is not None else None
                if state is not None:
                    if action == "tap":
                        state.tap_view = None
                    else:
                        state.hold_view = None
            elif action == "menu":
                state = r.chats.get(r.key(obj))
                if state is not None:
                    state.end_menu(param)
            elif r.active and action == "popup":
                state = r.lists.get(r.key(param.args[0]))
                if state is not None:
                    state.finish_show_menu(param)
            elif r.active and action == "attach" and not param.hasThrowable():
                r.attach(obj)
        except Exception as exc:
            r.log(action, exc)


class _Runtime:
    def __init__(self, api):
        self.api = api
        self.active = False
        self.hold_only = api.get_setting(_OPEN_MODE, "hold") == "hold"
        self.chats, self.lists, self.presses = {}, {}, {}
        self.installed, self.reported = set(), set()

    def key(self, obj):
        return self.api.identity(obj)

    def field(self, obj, name):
        return self.api.get_field(obj, name)

    def dp(self, value):
        return self.api.dp(value)

    def ui(self, name):
        return self.api.ui_class(name)

    def log(self, name, error):
        if name not in self.reported:
            self.reported.add(name)
            self.api.log("iOS Message Menu " + name + " — " + str(error))

    def hook(self, clazz, name, count, action, optional=False, first_type=None):
        key = (str(clazz.getName()), name, count, action)
        if key in self.installed:
            return
        for method in clazz.getDeclaredMethods():
            parameters = method.getParameterTypes()
            if (str(method.getName()) == name and len(parameters) == count
                    and (first_type is None or str(parameters[0].getName()) == first_type)):
                method.setAccessible(True)
                if self.api.hook_method(method, _Hook(self, action)) is not None:
                    self.installed.add(key)
                    return
        if not optional:
            raise RuntimeError("Недоступен метод " + name)

    def start(self):
        find = self.api.find_class
        self.chat_class = find("org.telegram.ui.ChatActivity").getClass()
        self.cell_class = find("org.telegram.ui.Cells.ChatMessageCell").getClass()
        self.root_class = find("org.telegram.ui.Components.ChatScrimPopupContainerLayout").getClass()
        self.row_class = find("org.telegram.ui.ActionBar.ActionBarMenuSubItem").getClass()
        self.joined_channel = find("org.telegram.messenger.MessageObject").TYPE_JOINED_CHANNEL
        self.locale = find("org.telegram.messenger.LocaleController")
        self.bounce_class = find("org.telegram.ui.Components.ButtonBounce")
        self.rect_class = self.ui("android.graphics.Rect")
        self.gradient_class = self.ui("android.graphics.drawable.GradientDrawable")
        self.inset_class = self.ui("android.graphics.drawable.InsetDrawable")
        self.view_class = self.ui("android.view.View")
        self.linear_params = self.ui("android.widget.LinearLayout$LayoutParams")
        self.android_utilities = find("org.telegram.messenger.AndroidUtilities")
        self.blur_focus = False
        try:
            shared = find("org.telegram.messenger.SharedConfig")
            self.blur_focus = shared.getDevicePerformanceClass() > shared.PERFORMANCE_CLASS_LOW
        except Exception as exc:
            self.log("размытие чата", exc)
        popup = find("org.telegram.ui.ActionBar.ActionBarPopupWindow").getClass()
        for clazz, name, count, action in (
            (self.chat_class, "createView", 1, "attach"),
            (self.chat_class, "onResume", 0, "attach"),
            (self.chat_class, "onFragmentDestroy", 0, "destroy"),
            (self.chat_class, "createMenu", 8, "menu"),
            (self.chat_class, "startMultiselect", 1, "select"),
            (popup, "showAtLocation", 4, "popup"),
            (self.cell_class, "onDraw", 1, "cell_draw"),
            (self.cell_class, "drawBackgroundInternal", 2, "bubble_draw"),
        ):
            self.hook(clazz, name, count, action)
        self.hook(self.chat_class, "dimBehindView", 3, "dim", True, "android.view.View")
        try:
            delegate = find("org.telegram.ui.ChatActivity$ChatMessageCellDelegate")
            if delegate is not None:
                self.hook(delegate.getClass(), "didLongPress", 3, "hold", True)
        except Exception as exc:
            self.log("удержание сообщения", exc)
        self.api.register_ui("Открытие меню", {
            "type": "card",
            "children": [{
                "type": "segments", "key": _OPEN_MODE, "default": "hold",
                "options": [
                    {"value": "hold", "text": "Удержание"},
                    {"value": "both", "text": "Касание и удержание"},
                ],
            }],
        }, self.change_mode, "open_mode")
        self.active = True
        try:
            self.attach(self.api.get_last_fragment())
        except Exception as exc:
            self.log("текущий чат", exc)

    def change_mode(self, key, value):
        if key == _OPEN_MODE:
            self.hold_only = value == "hold"

    def attach(self, chat):
        if chat is None or not self.chat_class.isInstance(chat):
            return
        list_view = chat.getChatListView()
        if list_view is None:
            return
        key = self.key(chat)
        current = self.chats.get(key)
        if current is not None and current.list_view == list_view:
            return
        self.detach(chat)
        state = _ChatMenu(self, chat, list_view)
        self.hook(list_view.getClass(), "onChildPressed", 4, "press", True)
        for name, action in (("onItemClickListener", "tap"), ("onItemLongClickListener", "hold")):
            listener = self.field(chat, name)
            if listener is not None:
                self.hook(listener.getClass(), "onItemClick", 4, action, True)
        self.chats[key], self.lists[self.key(list_view)] = state, state

    def press(self, state, param):
        cell, _, _, pressed = param.args
        key = self.key(cell)
        active = self.presses.get(key)
        if not _truth(pressed):
            if active is not None:
                active.update(False)
            return
        message = state.regular_message(cell)
        if message is None or cell.getCurrentMessagesGroup() is not None or self.bounce_class is None:
            return
        if active is None or active.message != message:
            active = _Press(self, state, cell, message)
            self.presses[key] = active
        active.update(True)
        param.setResult(None)

    def detach(self, chat):
        state = self.chats.pop(self.key(chat), None)
        if state is None:
            return
        self.lists.pop(self.key(state.list_view), None)
        for key, press in list(self.presses.items()):
            if press.state is state:
                self.presses.pop(key, None)
                press.bounce.setPressed(False)
                press.cell.invalidate()
                state.list_view.invalidate()

    def stop(self):
        self.active = False
        for state in list(self.chats.values()):
            self.detach(state.chat)


def on_load(api):
    global _runtime
    _runtime = _Runtime(api)
    _runtime.start()


def on_unload(api):
    global _runtime
    if _runtime is not None:
        _runtime.stop()
    _runtime = None
