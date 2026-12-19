# iOS Glass Flow for Glassify Extension API 5.
#
# Legacy Regular rim and shadow references from Telegram iOS:
# https://github.com/TelegramMessenger/Telegram-iOS/blob/4334a025cfdfcbf10ed5d98d5f07914797e7c19f/submodules/TelegramUI/Components/GlassBackgroundComponent/Sources/GlassBackgroundComponent.swift
# RoundedRectRefractionShaderString adapted from Kyant (Apache 2.0):
# https://github.com/Kyant0/AndroidLiquidGlass/blob/28df770f7a7b4e5aec58b3a27e4e242c72739625/backdrop/src/commonMain/kotlin/com/kyant/backdrop/internal/Shaders.kt

GLASSIFY_EXTENSION = {
    "id": "liquid_glass_studio",
    "name": "iOS Glass Flow",
    "description": "Живое стекло с преломлением в цветах темы Telegram.",
    "detail_layout": "sections",
    "avatar_base64": (
        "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"
    ),
    "version": "1.0",
    "api": 5,
    "min_glassify": "0.7.0",
    "min_exteragram": "13.2.2",
}

# Map Telegram's 0.8pt Regular outline and soft 4% shadow to Blur3.
_MATERIAL = {
    "intensity_scale": 1.0,
    "thickness_scale": 1.0,
    "stroke_inner_dp": 0.8,
    "stroke_outer_dp": 0.8,
    "shadow_alpha": 0.04,
    "overlay_alpha_scale": 1.0,
}
_DRAWABLE = "org.telegram.ui.Components.blur3.drawable.BlurredBackgroundDrawable"
_SOURCE = "org.telegram.utils.glass.source.GlassSourceRenderNode"
_runtime = None

# Kyant LiquidButton's rounded-rectangle lens operates in surface pixels.
# The input is our capture after vibrancy and the 2dp Gaussian blur.
_SHADER = r"""
uniform shader content;
uniform float2 halfSize;
uniform float4 radius;
uniform float bandPx;
uniform float amountPx;
uniform float4 themeTint;

float radiusAt(float2 point) {
    // Blur3 supplies the radii as bottom-right, top-right, bottom-left, top-left.
    return point.x >= 0.0
        ? (point.y <= 0.0 ? radius.y : radius.x)
        : (point.y <= 0.0 ? radius.w : radius.z);
}

float roundedRectDistance(float2 point, float cornerRadius) {
    float2 corner = abs(point) - (halfSize - float2(cornerRadius));
    return length(max(corner, 0.0)) + min(max(corner.x, corner.y), 0.0) - cornerRadius;
}

float2 roundedRectGradient(float2 point, float cornerRadius) {
    float2 corner = abs(point) - (halfSize - float2(cornerRadius));
    float2 outside = max(corner, 0.0);
    float outsideLength = length(outside);
    if (outsideLength > 0.0001) {
        return sign(point) * (outside / outsideLength);
    }
    float alongX = step(corner.y, corner.x);
    return sign(point) * float2(alongX, 1.0 - alongX);
}

float circleMap(float x) {
    return 1.0 - sqrt(max(0.0, 1.0 - x * x));
}

half4 main(float2 coord) {
    float2 point = coord - halfSize;
    float halfSpan = min(halfSize.x, halfSize.y);
    float corner = clamp(radiusAt(point), 0.0, halfSpan);
    float distance = roundedRectDistance(point, corner);
    float band = max(0.01, min(bandPx, halfSpan));
    float rim = clamp(1.0 + min(distance, 0.0) / band, 0.0, 1.0);
    float2 samplePoint = coord;
    if (rim > 0.0) {
        float gradRadius = min(corner * 1.5, halfSpan);
        float2 outward = roundedRectGradient(point, gradRadius);
        float amount = min(halfSpan, amountPx);
        samplePoint = clamp(coord - outward * (circleMap(rim) * amount),
                            float2(0.5), halfSize * 2.0 - 0.5);
    }
    half4 glass = content.eval(samplePoint);
    // The center keeps labels readable. The rim shows more of the lens.
    half opacity = half(themeTint.a - 0.18 * rim * rim);
    return half4(half3(themeTint.rgb) * opacity, opacity) + glass * (1.0 - opacity);
}
"""


def _class(api, name):
    return api.find_class(name).getClass()


def _method(clazz, name, count):
    for method in clazz.getDeclaredMethods():
        if str(method.getName()) == name and len(method.getParameterTypes()) == count:
            method.setAccessible(True)
            return method
    raise RuntimeError("Недоступен " + name)


def _glass_source(api, name, count=0):
    clazz = _class(api, "org.telegram.utils.glass.source." + name)
    for constructor in clazz.getConstructors():
        if len(constructor.getParameterTypes()) == count:
            return constructor.newInstance
    raise RuntimeError("Недоступен " + name)


def _field(clazz, name):
    field = clazz.getDeclaredField(name)
    field.setAccessible(True)
    return field


def _alpha(color, opacity):
    value = (int(color) & 0xFFFFFF) | (max(0, min(255, int(opacity))) << 24)
    return value if value < 0x80000000 else value - 0x100000000


def _mix_color(base, accent, weight):
    result = 0
    for shift in (16, 8, 0):
        channel = ((base >> shift) & 255) * (1.0 - weight) + ((accent >> shift) & 255) * weight
        result |= round(channel) << shift
    return _alpha(result, 255)


def _theme_tint(color):
    # Use the drawable's live Telegram palette. Keep enough backdrop for the
    # Kyant lens when the Android provider specifies a very dense tint.
    red, green, blue = ((color >> shift) & 255 for shift in (16, 8, 0))
    opacity = max(0.70, min(0.82, ((color >> 24) & 255) / 255.0))
    return red / 255.0, green / 255.0, blue / 255.0, opacity


class _RecordHook(MethodHook):
    def __init__(self, engine):
        self.engine = engine

    def before_hooked_method(self, param):
        engine = self.engine
        if not engine.active:
            return
        try:
            drawable = engine.record(param.thisObject)
            if drawable is not None:
                param.setResult(None)
                engine.note_frame(drawable)
        except Exception as exc:
            if not engine.logged:
                engine.logged = True
                engine.api.log("Kyant: кадр передан штатному рендереру: " + str(exc))


class _KyantEngine:
    def __init__(self, api):
        self.api = api
        self.active = False
        self.logged = False
        self.effects = {}
        self.layers = {}
        self.preview_drawables = ()
        self.preview_rendered = set()
        self.interface_rendered = False
        self.preview_update = None
        self.header = None
        self.read = api.get_field
        ui = api.ui_class
        self.Node = ui("android.graphics.RenderNode")
        self.Render = ui("android.graphics.RenderEffect")
        self.shader = ui("android.graphics.RuntimeShader")(_SHADER)
        density = api.dp(100) / 100.0
        self.band = 12.0 * density
        self.amount = 24.0 * density
        matrix = ui("android.graphics.ColorMatrix")()
        matrix.setSaturation(1.5)
        vibrancy = self.Render.createColorFilterEffect(
            ui("android.graphics.ColorMatrixColorFilter")(matrix),
        )
        blur = self.Render.createBlurEffect(2.0 * density, 2.0 * density,
                                            ui("android.graphics.Shader$TileMode").CLAMP)
        self.backdrop = self.Render.createChainEffect(blur, vibrancy)
        self.Render.createRuntimeShaderEffect(self.shader, "content")

        owner = _class(api, _DRAWABLE)
        impl = _class(api, _DRAWABLE + "$ImplRenderNode")
        props = _class(api, _DRAWABLE + "$Props")
        self.source_class = _class(api, _SOURCE)
        self.owner = _field(impl, "this$0")
        self.output = _field(impl, "renderNode")
        self.native_lens = _field(impl, "liquidGlassEffect")
        self.invalidated = _field(impl, "invalidated")
        self.props = _field(owner, "boundProps")
        self.tint = _field(owner, "backgroundColor")
        self.bounds = _field(props, "boundsWithPadding")
        self.radii = _field(props, "shaderRadii")
        self.arrow = _field(props, "arrowSide")
        self.arrow_height = _field(props, "arrowHeight")
        try:
            self.arrow_none = _field(owner, "ARROW_NONE").getInt(None)
        except Exception:
            self.arrow_none = -1  # Android builds may inline this constant.
        self.raw = _field(self.source_class, "renderNode")
        self.noise = _field(self.source_class, "scrollableNoiseSuppressor")
        self.wallpaper = _field(self.source_class, "underSource")
        self.capture = self.sharp_index = None
        try:
            self.capture = _field(self.source_class, "glassCaptureSourceCanvas")
            index = _class(api, "org.telegram.utils.glass.GlassCaptureSourceCanvas$SourceIndex")
            self.sharp_index = index.getField("SHARP").get(None)
        except Exception:
            # Builds with DownscaleScrollableNoiseSuppressor still keep raw tiles.
            pass

        # Liquid Core's custom draw uses its own backdrop and display list.
        if api.hook_method(_method(impl, "record", 0), _RecordHook(self)) is None:
            raise RuntimeError("не удалось подключить рендерер Kyant")
        self.active = True

    def effect(self, width, height, radii, tint):
        key = (width, height, radii, tint)
        effect = self.effects.get(key)
        if effect is not None:
            return effect
        self.shader.setFloatUniform("halfSize", width / 2.0, height / 2.0)
        self.shader.setFloatUniform("radius", *radii)
        self.shader.setFloatUniform("bandPx", self.band)
        self.shader.setFloatUniform("amountPx", self.amount)
        self.shader.setFloatUniform("themeTint", *tint)
        lens = self.Render.createRuntimeShaderEffect(self.shader, "content")
        effect = self.Render.createChainEffect(lens, self.backdrop)
        if len(self.effects) >= 48:
            self.effects.pop(next(iter(self.effects)))
        self.effects[key] = effect
        return effect

    def sharp_tiles(self, noise, left, top, right, bottom):
        parts = self.read(noise, "rectRenderNodes")
        count = self.read(noise, "rectRenderNodesCount")
        if parts is None or count is None:
            return ()
        tiles = []
        for index in range(int(count)):
            part = parts.get(index)
            pos = self.read(part, "position")
            if pos is None or pos.right <= left or pos.left >= right or pos.bottom <= top or pos.top >= bottom:
                continue
            node = self.read(part, "renderNode")
            if node is not None and node.hasDisplayList():
                scale = pos.width() / max(1, node.getWidth())
                tiles.append((node, float(pos.left), float(pos.top), float(scale)))
        return tiles

    def sharp_source(self, source, left, top, right, bottom):
        if self.capture is not None:
            bridge = self.capture.get(source)
            if bridge is not None:
                capture = self.read(bridge, "this$0")
                if self.sharp_index is not None and capture is not None and int(self.read(capture, "positionsCount") or 0):
                    return capture.getSource(self.sharp_index), ()
                return None, ()
        noise = self.noise.get(source)
        if noise is not None:
            return None, self.sharp_tiles(noise, left, top, right, bottom)
        raw = self.raw.get(source)
        if raw is not None and raw.hasDisplayList():
            return None, ((raw, 0.0, 0.0, 1.0),)
        return None, ()

    def record(self, impl):
        if self.native_lens.get(impl) is None:
            return None
        drawable = self.owner.get(impl)
        props = self.props.get(drawable)
        # Same test as Props.hasArrow(): the client's left arrow is 0.
        if self.arrow.getInt(props) != self.arrow_none and self.arrow_height.getFloat(props) > 0:
            return None
        color = self.tint.getInt(drawable)
        if ((color >> 24) & 255) == 255:
            return None
        source = drawable.getUnwrappedSource()
        if not self.source_class.isInstance(source):
            return None
        bounds = self.bounds.get(props)
        width, height = bounds.width(), bounds.height()
        if min(width, height) <= 0:
            return None
        left = float(bounds.left + drawable.getSourceOffsetX())
        top = float(bounds.top + drawable.getSourceOffsetY())
        right, bottom = left + width, top + height
        sharp, tiles = self.sharp_source(source, left, top, right, bottom)
        if sharp is None and not tiles:
            return None

        corners = self.radii.get(props)
        radii = tuple(round(float(corners[i]), 2) for i in (4, 2, 6, 0))
        effect = self.effect(width, height, radii, _theme_tint(color))
        key = self.api.identity(impl)
        entry = self.layers.get(key)
        if entry is None or entry[0] != impl:
            entry = (impl, drawable, self.Node("Kyant glass"))
            if len(self.layers) >= 64:
                _, old, _ = self.layers.pop(next(iter(self.layers)))
                old.invalidateDisplayList()
            self.layers[key] = entry
        layer = entry[2]
        layer.setPosition(0, 0, width, height)
        layer.setRenderEffect(effect)
        capture = layer.beginRecording()
        try:
            capture.translate(-left, -top)
            wallpaper = self.wallpaper.get(source)
            if wallpaper is not None:
                wallpaper.draw(capture, left, top, right, bottom)
            if sharp is not None:
                sharp.draw(capture, left, top, right, bottom)
            else:
                for node, x, y, scale in tiles:
                    checkpoint = capture.save()
                    capture.translate(x, y)
                    if scale != 1.0:
                        capture.scale(scale, scale)
                    capture.drawRenderNode(node)
                    capture.restoreToCount(checkpoint)
            if self.header is not None:
                try:
                    self.header.draw(drawable, capture, left, top, right, bottom)
                except Exception as exc:
                    self.header.log(exc)
        finally:
            layer.endRecording()

        output = self.output.get(impl)
        output.setPosition(0, 0, width, height)
        canvas = output.beginRecording()
        try:
            canvas.drawRenderNode(layer)
        finally:
            output.endRecording()
        self.invalidated.setBoolean(impl, False)
        return drawable

    def watch_preview(self, drawables, update):
        self.preview_drawables = drawables
        self.preview_rendered.clear()
        self.preview_update = update

    def note_frame(self, drawable):
        if drawable in self.preview_drawables:
            identity = self.api.identity(drawable)
            if identity in self.preview_rendered:
                return
            self.preview_rendered.add(identity)
        elif not self.interface_rendered:
            self.interface_rendered = True
            self.api.log("Kyant: записан первый кадр вне предпросмотра")
        else:
            return
        if self.preview_update is not None:
            self.api.schedule(self.preview_update, 0)

    def close(self):
        self.active = False
        for _, drawable, _ in self.layers.values():
            drawable.invalidateDisplayList()
        self.layers.clear()
        self.effects.clear()
        self.preview_update = None
        self.preview_drawables = ()
        self.preview_rendered.clear()


class _HeaderHook(MethodHook):
    def __init__(self, header, event):
        self.header = header
        self.event = event

    def after_hooked_method(self, param):
        header = self.header
        if not header.active or header.replaying:
            return
        try:
            if self.event == "resume":
                header.enter(param.thisObject)
            elif self.event == "leave":
                if param.thisObject == header.chat:
                    header.leave()
            elif header.chat is not None:
                header.fade_drawn(param.thisObject)
        except Exception as exc:
            header.log(exc)


class _ChatHeader:
    def __init__(self, engine):
        self.api = engine.api
        self.read = engine.read
        self.active = False
        self.replaying = False
        self.logged = False
        self.chat = None
        self.generation = 0
        self.targets = {}
        self.layer = None
        self.signature = None
        self.chat_class = _class(self.api, "org.telegram.ui.ChatActivity")
        self.pseudo = _class(self.api, "org.telegram.ui.Components.blur3.BlurredBackgroundWithFadeDrawable")
        self.telegram = None
        try:
            self.telegram = _class(self.api, "org.telegram.utils.glass.fade.GlassFadeBlurredDrawable")
        except Exception:
            pass
        for name, event in (("onResume", "resume"), ("onPause", "leave")):
            if self.api.hook_method(_method(self.chat_class, name, 0), _HeaderHook(self, event)) is None:
                raise RuntimeError("Не удалось подключить шапку чата")
        for fade_class in (self.pseudo, self.telegram):
            if fade_class is not None:
                self.api.hook_method(_method(fade_class, "draw", 1), _HeaderHook(self, "fade"))

    def log(self, exc):
        if not self.logged:
            self.logged = True
            self.api.log("Размытие шапки Kyant: " + str(exc))

    def start(self):
        self.active = True
        current = self.api.get_last_fragment()
        if current is not None and self.chat_class.isInstance(current):
            self.enter(current)

    def enter(self, chat):
        self.leave()
        self.chat = chat
        generation = self.generation

        def refresh():
            if self.active and self.generation == generation:
                try:
                    self.collect()
                except Exception as exc:
                    self.log(exc)

        # Match the chat layout and the native overlay's short reveal.
        for delay in (0, 96, 192, 320, 480, 720):
            self.api.schedule(refresh, delay)

    def invalidate(self):
        for view, drawable in self.targets.values():
            drawable.invalidateDisplayList()
            view.invalidate()

    def leave(self):
        self.generation += 1
        self.invalidate()
        self.targets.clear()
        self.chat = None
        self.layer = None
        self.signature = None

    def is_top_fade(self, fade):
        if fade is None:
            return False
        if self.pseudo.isInstance(fade):
            return int(self.read(fade, "fadeHeight") or 0) < 0
        if self.telegram is not None and self.telegram.isInstance(fade):
            direction = self.read(fade, "direction")
            return direction is not None and str(direction.name()) == "TOP"
        return False

    def collect(self):
        if self.chat is None:
            return
        bar = self.read(self.chat, "actionBar")
        if bar is None:
            return
        roots = (bar, self.read(self.chat, "fragmentContextViewWrapper"),
                 self.read(self.chat, "fragmentLocationContextViewWrapper"))

        targets = {}
        for name in ("glassDrawable", "glassDrawableBack", "glassDrawableMenu"):
            drawable = self.read(bar, name)
            if drawable is not None:
                targets[self.api.identity(drawable)] = (bar, drawable)
        glass_engine = self.read(self.chat, "glassEngine")
        states = self.read(glass_engine, "viewPositionStates") if glass_engine is not None else None
        if states is not None:
            for index in range(states.size()):
                state = states.get(index)
                lens = self.read(state, "drawable")
                view = self.read(state, "view")
                if lens is None or view is None or not self.read(lens, "liquidGlassEffectAllowed"):
                    continue
                ancestor = view
                for _ in range(8):
                    if ancestor is None or not hasattr(ancestor, "getParent"):
                        break
                    if ancestor in roots:
                        targets[self.api.identity(lens)] = (view, lens)
                        break
                    ancestor = ancestor.getParent()
        for key in self.targets.keys() - targets.keys():
            view, lens = self.targets[key]
            lens.invalidateDisplayList()
            view.invalidate()
        added = targets.keys() - self.targets.keys()
        self.targets = targets

        self.layer = None
        parents = (self.read(self.chat, "fragmentView"), bar.getParent(),
                   self.read(self.chat, "contentView"))
        for parent in parents:
            if parent is None or not hasattr(parent, "getChildCount"):
                continue
            for index in range(parent.getChildCount() - 1, -1, -1):
                candidate = parent.getChildAt(index)
                # The mounted fade is a passive full-width View. This also
                # skips native keyboard/menu fades and inner dialog controls.
                if (str(candidate.getClass().getName()) != "android.view.View" or candidate.isClickable()
                        or 0 < candidate.getWidth() < parent.getWidth() - self.api.dp(16)):
                    continue
                fade = candidate.getBackground()
                if self.is_top_fade(fade) and candidate.isShown():
                    base = self.read(fade, "drawable") if self.pseudo.isInstance(fade) else fade
                    if base is not None:
                        self.layer = (candidate, fade, base)
                        break
            if self.layer is not None:
                break
        self.refresh()
        if self.layer is not None:
            for key in added:
                view, lens = self.targets[key]
                lens.invalidateDisplayList()
                view.invalidate()

    def refresh(self):
        signature = None
        if self.layer is not None:
            view, fade, base = self.layer
            bounds = fade.getBounds()
            signature = (self.api.identity(view), self.api.identity(fade), int(fade.getAlpha()),
                         round(view.getAlpha() * 255), view.isShown(), view.getX(), view.getY(),
                         bounds.left, bounds.top, bounds.right, bounds.bottom,
                         base.getSourceOffsetX(), base.getSourceOffsetY(), base.hasDisplayList(),
                         self.read(fade, "fadeHeight"))
        if signature != self.signature:
            self.signature = signature
            self.invalidate()

    def fade_drawn(self, fade):
        if self.layer is not None and self.layer[1] == fade:
            self.refresh()
        elif self.is_top_fade(fade):
            # A mode change can replace the drawable while the chat is open.
            host = fade.getCallback()
            if host is not None and hasattr(host, "getParent"):
                bar = self.read(self.chat, "actionBar")
                if bar is not None and host.getParent() in (
                    bar.getParent(), self.read(self.chat, "fragmentView"), self.read(self.chat, "contentView"),
                ):
                    self.collect()

    def draw(self, drawable, canvas, left, top, right, bottom):
        if not self.active or self.layer is None or self.replaying:
            return
        target = self.targets.get(self.api.identity(drawable))
        if target is None or target[1] != drawable:
            return
        anchor = target[0]
        host, fade, base = self.layer
        if (not anchor.isAttachedToWindow() or not host.isAttachedToWindow()
                or not host.isShown() or host.getBackground() != fade
                or anchor.getRootView() != host.getRootView() or not base.hasDisplayList()):
            return
        alpha = round(float(host.getAlpha()) * 255.0)
        bounds = fade.getBounds()
        if alpha <= 0 or fade.getAlpha() <= 0 or bounds.isEmpty():
            return

        # Both drawables use the chat's capture-root coordinates.
        x, y = float(base.getSourceOffsetX()), float(base.getSourceOffsetY())
        if (left >= x + bounds.right or right <= x + bounds.left
                or top >= y + bounds.bottom or bottom <= y + bounds.top):
            return
        saved = canvas.save()
        self.replaying = True
        try:
            canvas.translate(x, y)
            canvas.clipRect(bounds)
            if alpha < 255:
                canvas.saveLayerAlpha(float(bounds.left), float(bounds.top),
                                      float(bounds.right), float(bounds.bottom), alpha)
            fade.draw(canvas)
        finally:
            self.replaying = False
            canvas.restoreToCount(saved)

    def close(self):
        self.active = False
        self.leave()


class _Runtime:
    def __init__(self, api):
        self.api = api
        self.page = None
        self.active = True
        self.engine = None
        self.engine_error = ""

    def start(self):
        try:
            self.engine = _KyantEngine(self.api)
        except Exception as exc:
            self.engine_error = str(exc).partition("\n")[0][:160]
            self.api.log("Kyant · системный рендерер: " + str(exc))
        if self.engine is not None:
            try:
                self.engine.header = _ChatHeader(self.engine)
                self.engine.header.start()
            except Exception as exc:
                self.api.log("Размытие шапки Kyant: " + str(exc))
        self.api.set_material_profile(_MATERIAL)
        self.api.register_native_ui("Предпросмотр", self.open, "studio")

    def open(self, context, provider):
        page = _Page(self, context, provider)
        self.page = page
        if self.engine is not None:
            self.engine.watch_preview(page.glass_layers, page.update_renderer_label)
        page.schedule_capture()
        return page.root

    def close(self):
        self.active = False
        self.page = None
        try:
            if self.engine is not None:
                try:
                    if self.engine.header is not None:
                        self.engine.header.close()
                finally:
                    self.engine.close()
        finally:
            self.api.set_material_profile(None)


class _Page:
    def __init__(self, runtime, context, provider):
        self.runtime = runtime
        self.api = runtime.api
        self.context = context
        self.provider = provider
        self.dp, self.ui = self.api.dp, self.api.ui_class
        self.colors = {name: self.api.ui_theme_color(name, provider)
                       for name in ("text", "secondary", "accent", "surface")}
        self.reference = False
        self.glass_layers = ()
        self.capture_size = None
        self.capture_attempts = 0
        self.preview_unavailable = False
        self.refracts = False
        self.waiting_for_frame = True

        self.root = self.column()
        self.add(self.root, self.label("iOS Glass Flow", 16, "accent"))
        self.build_scene()
        self.status = self.label("", 13, "secondary")
        self.add(self.root, self.status, gap=8)
        self.compare = self.label("Показать исходный кадр", 15, "accent")
        self.compare.setGravity(17)
        self.compare.setBackground(self.rounded(self.colors["surface"], 14))
        self.compare.setFocusable(True)
        self.api.ui_on_click(self.compare, self.toggle_reference)
        self.add(self.root, self.compare, 44, 4)
        self.refresh_status()

    def column(self):
        view = self.ui("android.widget.LinearLayout")(self.context)
        view.setOrientation(1)
        return view

    def row(self):
        view = self.ui("android.widget.LinearLayout")(self.context)
        view.setGravity(16)
        return view

    def label(self, text, size, color):
        view = self.ui("android.widget.TextView")(self.context)
        view.setText(text)
        view.setTextSize(float(size))
        view.setTextColor(self.colors[color])
        view.setGravity(8388611 | 16)
        return view

    def rounded(self, color, radius):
        shape = self.ui("android.graphics.drawable.GradientDrawable")()
        shape.setColor(int(color))
        shape.setCornerRadius(float(self.dp(radius)))
        return shape

    def add(self, parent, child, height=-2, gap=0):
        params = self.ui("android.widget.LinearLayout$LayoutParams")(-1, height if height < 0 else self.dp(height))
        params.topMargin = self.dp(gap)
        parent.addView(child, params)

    def add_weighted(self, parent, child, height, gap=0):
        params = self.ui("android.widget.LinearLayout$LayoutParams")(0, self.dp(height), 1.0)
        params.setMarginStart(self.dp(gap))
        parent.addView(child, params)

    def frame(self):
        return self.ui("android.widget.FrameLayout")(self.context)

    def mount(self, parent, view, width, height, x=0, y=0):
        params = self.ui("android.widget.FrameLayout$LayoutParams")(width, height, 51)
        params.leftMargin = self.dp(x)
        params.topMargin = self.dp(y)
        parent.addView(view, params)
        return params

    def build_scene(self):
        self.frame_view, self.backdrop = self.frame(), self.frame()
        self.frame_view.setBackground(self.rounded(self.colors["surface"], 20))
        self.frame_view.setClipToOutline(True)
        self.frame_view.setImportantForAccessibility(4)
        self.mount(self.frame_view, self.backdrop, -1, -1)
        self.backdrop.setBackgroundColor(self.colors["surface"])
        self.add(self.root, self.frame_view, 208, 8)
        self.wallpaper = self.ui("android.widget.ImageView")(self.context)
        self.wallpaper.setScaleType(self.ui("android.widget.ImageView$ScaleType").CENTER_CROP)
        self.mount(self.backdrop, self.wallpaper, -1, -1)
        try:
            sample = self.ui("org.telegram.ui.Cells.ThemePreviewMessagesCell")(
                self.context, None, 0, 0, self.provider,
            )
            for index, cell in enumerate(sample.getCells()):
                if cell is not None and cell.getParent() is not None:
                    sample.removeView(cell)
                    self.mount(self.backdrop, cell, -1, -2, y=10 + index * 58)
        except Exception as exc:
            self.api.log("Сообщения предпросмотра: " + str(exc))

        self.add_reply()
        self.chrome = self.frame()
        self.chrome.setVisibility(4)
        self.mount(self.frame_view, self.chrome, -1, -1)
        try:
            self.build_native_glass()
        except Exception as exc:
            self.preview_unavailable = True
            self.api.log("Нативное стекло iOS Glass Flow: " + str(exc))

    def chat_color(self, key, fallback):
        try:
            theme = _class(self.api, "org.telegram.ui.ActionBar.Theme")
            key_id = theme.getField(key).getInt(None)
            if self.provider is not None:
                color = self.provider.getColor(key_id)
            else:
                fragment = self.api.get_last_fragment()
                color = fragment.getThemedColor(key_id) if fragment is not None else fallback
            return int(color) if int(color) & 0xFF000000 else fallback
        except Exception:
            return fallback

    def add_reply(self):
        # The quote crosses the top of the input island, and the outgoing
        # bubble's right edge and timestamp run under the round mic button.
        self.reply = self.column()
        fallback = _mix_color(self.colors["surface"], self.colors["accent"], 0.22)
        fill = self.chat_color("key_chat_outBubble", fallback)
        text = self.chat_color("key_chat_messageTextOut", self.colors["text"])
        ink = self.chat_color("key_chat_outReplyLine", self.colors["accent"])
        self.reply.setBackground(self.rounded(_mix_color(fill, ink, 0.15), 15))
        self.reply.setPadding(self.dp(12), self.dp(9), self.dp(13), self.dp(6))

        quote = self.row()
        quote.setBackground(self.rounded(_alpha(ink, 46), 7))
        bar = self.ui("android.view.View")(self.context)
        bar.setBackground(self.rounded(_alpha(ink, 255), 2))
        lp = self.ui("android.widget.LinearLayout$LayoutParams")
        bar_params = lp(self.dp(3), -1)
        bar_params.setMarginStart(self.dp(3))
        quote.addView(bar, bar_params)
        quoted_text = self.label("Как выглядит новое стекло?", 14, "text")
        quoted_text.setTextColor(text)
        quoted_text.setPadding(self.dp(8), 0, self.dp(4), 0)
        quoted_text.setSingleLine(True)
        self.add_weighted(quote, quoted_text, 28)
        self.add(self.reply, quote, 28)

        body = self.label("Вот как преломляется текст.", 15, "text")
        body.setTextColor(text)
        body.setSingleLine(True)
        self.add(self.reply, body, 23, 2)
        time = self.label("12:42", 11, "secondary")
        time.setTextColor(_alpha(text, 190))
        time.setGravity(8388613 | 16)
        self.add(self.reply, time, 16)

        params = self.ui("android.widget.FrameLayout$LayoutParams")(-1, -2, 83)
        params.leftMargin = self.dp(26)
        params.rightMargin = self.dp(10)
        params.bottomMargin = self.dp(2)
        self.backdrop.addView(self.reply, params)

    def icon(self, names):
        icon = self.ui("android.widget.ImageView")(self.context)
        icon.setScaleType(self.ui("android.widget.ImageView$ScaleType").CENTER)
        resources = self.context.getResources()
        for name in names:
            res = resources.getIdentifier(name, "drawable", self.context.getPackageName())
            if res:
                icon.setImageResource(res)
                break
        icon.setColorFilter(self.colors["text"])
        return icon

    def build_native_glass(self):
        root = _glass_source(self.api, "GlassSourceColor")()
        root.setColor(self.colors["surface"])
        self.fallback = _glass_source(self.api, "GlassSourceWrapped")()
        self.fallback.setSource(root)
        RenderSource = _glass_source(self.api, "GlassSourceRenderNode", 1)
        self.sharp = RenderSource(self.fallback)
        self.frosted = RenderSource(self.fallback)
        self.frosted.setBlur(float(self.dp(36)))

        Theme = _class(self.api, "org.telegram.ui.ActionBar.Theme")
        self.theme = Theme
        color_key = Theme.getField("key_chat_messagePanelBackground").getInt(None)
        Themed = self.ui("org.telegram.ui.Components.blur3.drawable.color.BlurredBackgroundColorProviderThemed")
        Drawable = self.ui(_DRAWABLE)
        panel = Drawable(self.sharp, self.frosted, self.fallback)
        mic = Drawable(self.sharp, self.frosted, self.fallback)
        for drawable, key in ((panel, "key_chat_compact_inputGlassOutline"),
                              (mic, "key_chat_compact_buttonGlassOutline")):
            tint = Themed(self.provider, color_key)
            try:
                tint.setCompactOutlineKey(Theme.getField(key).getInt(None))
            except Exception:
                # Early versions of the native glass leave this outline to Blur3.
                pass
            drawable.setColorProvider(tint)
            drawable.setLiquidGlassEffectAllowed()

        self.glass_layers = (panel, mic)
        if self.runtime.engine is not None:
            panel.shouldHaveDisplayList()
            native = self.api.get_field(panel, "renderNodeImpl")
            self.refracts = native is not None and self.api.get_field(native, "liquidGlassEffect") is not None
        self.panel = self.ui("org.telegram.ui.Components.chat.ChatInputViewsContainer")(self.context)
        # This preview never subscribes to IME or window inset changes.
        Insets = self.ui("org.telegram.ui.Components.inset.WindowInsetsStateHolder")
        self.panel.setWindowInsetsProvider(Insets(None))
        self.panel.setInputIslandBubbleDrawable(panel)
        self.panel.setUnderKeyboardBackgroundDrawable(Drawable(self.frosted, self.frosted, self.fallback))
        self.panel.setInputBubbleHeight(float(self.dp(46)))
        self.panel.setInputBubbleOffsets(float(self.dp(12)), float(self.dp(66)))
        self.panel.checkInsets()
        self.mount(self.chrome, self.panel, -1, -1)

        contents = self.row()
        params = self.mount(self.panel.getInputIslandBubbleContainer(), contents, -1, self.dp(46), x=12)
        params.rightMargin = self.dp(66)
        contents.setLayoutParams(params)
        lp = self.ui("android.widget.LinearLayout$LayoutParams")
        contents.addView(self.icon(("input_smile", "msg_sticker")), lp(self.dp(42), -1))
        self.add_weighted(contents, self.label("Сообщение", 15, "secondary"), 46)
        contents.addView(self.icon(("msg_input_attach2", "input_attach")), lp(self.dp(42), -1))

        self.mic_view = self.icon(("input_mic", "msg_voice"))
        mic.setPadding(self.dp(4))
        mic.setRadius(float(self.dp(23)))
        self.mic_view.setBackground(mic)
        params = self.ui("android.widget.FrameLayout$LayoutParams")(self.dp(54), self.dp(54), 85)
        params.rightMargin = self.dp(6)
        params.bottomMargin = self.dp(5)
        self.chrome.addView(self.mic_view, params)

    def schedule_capture(self):
        if self.runtime.active and self.runtime.page is self:
            self.api.schedule(self.capture, 24)

    def capture_wallpaper(self, width, height):
        wallpaper = _method(self.theme, "getCachedWallpaperNonBlocking", 0).invoke(None)
        if wallpaper is None:
            return
        state = wallpaper.getConstantState()
        if state is not None:
            wallpaper = state.newDrawable(self.context.getResources()).mutate()

        config = self.ui("android.graphics.Bitmap$Config").ARGB_8888
        bitmap = self.ui("android.graphics.Bitmap").createBitmap(width, height, config)
        canvas = self.ui("android.graphics.Canvas")(bitmap)
        canvas.drawColor(self.colors["surface"])
        bounds = wallpaper.copyBounds()
        try:
            w, h = wallpaper.getIntrinsicWidth(), wallpaper.getIntrinsicHeight()
            if w > 0 and h > 0:
                scale = max(width / w, height / h)
                w, h = round(w * scale), round(h * scale)
                left, top = (width - w) // 2, (height - h) // 2
                wallpaper.setBounds(left, top, left + w, top + h)
            else:
                wallpaper.setBounds(0, 0, width, height)
            wallpaper.draw(canvas)
        finally:
            wallpaper.setBounds(bounds)
        self.wallpaper.setImageBitmap(bitmap)

    def draw_backdrop(self, canvas):
        checkpoint = canvas.save()
        try:
            self.backdrop.draw(canvas)
            return
        except Exception as exc:
            self.api.log("Запись сообщений для предпросмотра: " + str(exc))
        finally:
            canvas.restoreToCount(checkpoint)
        canvas.drawColor(self.colors["surface"])
        self.wallpaper.draw(canvas)
        checkpoint = canvas.save()
        try:
            canvas.translate(float(self.reply.getLeft()), float(self.reply.getTop()))
            self.reply.draw(canvas)
        finally:
            canvas.restoreToCount(checkpoint)

    def capture_fallback(self, width, height):
        config = self.ui("android.graphics.Bitmap$Config").ARGB_8888
        bitmap = self.ui("android.graphics.Bitmap").createBitmap(width, height, config)
        self.draw_backdrop(self.ui("android.graphics.Canvas")(bitmap))
        layer = _glass_source(self.api, "GlassSourceBitmap")()
        layer.setBitmap(bitmap)
        layer.setParentSize(width, height, 0)
        self.fallback.setSource(layer)

    def capture(self):
        if not self.runtime.active or self.runtime.page is not self or self.preview_unavailable:
            return
        width, height = self.backdrop.getWidth(), self.backdrop.getHeight()
        if not self.root.isAttachedToWindow() or width <= 0 or height <= 0:
            self.capture_attempts += 1
            if self.capture_attempts < 24:
                self.schedule_capture()
            return
        if self.capture_size == (width, height):
            return
        try:
            try:
                self.capture_wallpaper(width, height)
            except Exception as exc:
                self.api.log("Обои предпросмотра: " + str(exc))

            self.capture_fallback(width, height)
            canvas = self.sharp.beginRecording(width, height)
            try:
                self.draw_backdrop(canvas)
            finally:
                self.sharp.endRecording()
            canvas = self.frosted.beginRecording(width, height)
            try:
                self.sharp.draw(canvas, 0.0, 0.0, float(width), float(height))
            finally:
                self.frosted.endRecording()

            self.capture_size = (width, height)
            self.glass_layers[1].setSourceOffset(float(self.mic_view.getLeft()), float(self.mic_view.getTop()))
            self.apply_material()
            self.chrome.setVisibility(4 if self.reference else 0)
            if self.refracts and self.runtime.engine is not None:
                self.api.schedule(self.check_renderer, 400)
        except Exception as exc:
            self.preview_unavailable = True
            self.chrome.setVisibility(4)
            self.refresh_status()
            self.api.log("Запись сцены предпросмотра: " + str(exc))

    def apply_material(self):
        progress = max(1, min(100, self.api.current_strength())) / 100.0
        intensity = (0.05 + 1.40 * progress) * _MATERIAL["intensity_scale"]
        thickness = self.dp((4.0 + 14.0 * progress) * _MATERIAL["thickness_scale"])
        for drawable in self.glass_layers:
            drawable.setIntensity(float(intensity))
            drawable.setThickness(thickness)
            drawable.setStrokeWidth(float(self.dp(_MATERIAL["stroke_inner_dp"])),
                                    float(self.dp(_MATERIAL["stroke_outer_dp"])))
            drawable.setShadowAlpha(float(_MATERIAL["shadow_alpha"]))
            drawable.invalidateDisplayList()
        self.panel.invalidate()
        self.mic_view.invalidate()

    def check_renderer(self):
        self.waiting_for_frame = False
        self.update_renderer_label()

    def update_renderer_label(self):
        if self.runtime.active and self.runtime.page is self:
            self.refresh_status()

    def refresh_status(self):
        engine = self.runtime.engine
        if self.reference:
            message = "Исходный кадр"
        elif self.preview_unavailable:
            message = "Нативный предпросмотр недоступен"
        elif engine is None:
            message = "Штатное стекло · преломление недоступно"
            if self.runtime.engine_error:
                message += "\n" + self.runtime.engine_error
        elif not self.refracts:
            message = "Включите Liquid Glass в exteraGram"
        elif len(engine.preview_rendered) == len(self.glass_layers):
            message = "Предпросмотр · преломление активно"
        elif engine.preview_rendered:
            message = "Преломление на одном элементе"
        elif self.waiting_for_frame:
            message = "Ожидается кадр с преломлением"
        else:
            message = "Предпросмотр · штатное стекло, преломление недоступно"
        if engine is not None and engine.interface_rendered and not self.reference:
            message += "\nКадр с преломлением в интерфейсе подтверждён"
        self.status.setText(message)

    def toggle_reference(self):
        if not self.runtime.active or self.runtime.page is not self:
            return
        self.reference = not self.reference
        self.compare.setText("Вернуть стекло" if self.reference else "Показать исходный кадр")
        if not self.preview_unavailable:
            if self.capture_size != (self.backdrop.getWidth(), self.backdrop.getHeight()):
                self.capture_attempts = 0
                self.capture()
            elif self.capture_size is not None:
                self.chrome.setVisibility(4 if self.reference else 0)
        self.refresh_status()


def on_load(api):
    global _runtime
    _runtime = _Runtime(api)
    _runtime.start()


def on_unload(api):
    global _runtime
    runtime, _runtime = _runtime, None
    if runtime is not None:
        runtime.close()

# Apache License for the adapted Kyant rounded-rectangle refraction
# Copyright 2025 Kyant (AndroidLiquidGlass)
# https://github.com/Kyant0/AndroidLiquidGlass
#
#                                  Apache License
#                            Version 2.0, January 2004
#                         http://www.apache.org/licenses/
#
#    TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION
#
#    1. Definitions.
#
#       "License" shall mean the terms and conditions for use, reproduction,
#       and distribution as defined by Sections 1 through 9 of this document.
#
#       "Licensor" shall mean the copyright owner or entity authorized by
#       the copyright owner that is granting the License.
#
#       "Legal Entity" shall mean the union of the acting entity and all
#       other entities that control, are controlled by, or are under common
#       control with that entity. For the purposes of this definition,
#       "control" means (i) the power, direct or indirect, to cause the
#       direction or management of such entity, whether by contract or
#       otherwise, or (ii) ownership of fifty percent (50%) or more of the
#       outstanding shares, or (iii) beneficial ownership of such entity.
#
#       "You" (or "Your") shall mean an individual or Legal Entity
#       exercising permissions granted by this License.
#
#       "Source" form shall mean the preferred form for making modifications,
#       including but not limited to software source code, documentation
#       source, and configuration files.
#
#       "Object" form shall mean any form resulting from mechanical
#       transformation or translation of a Source form, including but
#       not limited to compiled object code, generated documentation,
#       and conversions to other media types.
#
#       "Work" shall mean the work of authorship, whether in Source or
#       Object form, made available under the License, as indicated by a
#       copyright notice that is included in or attached to the work
#       (an example is provided in the Appendix below).
#
#       "Derivative Works" shall mean any work, whether in Source or Object
#       form, that is based on (or derived from) the Work and for which the
#       editorial revisions, annotations, elaborations, or other modifications
#       represent, as a whole, an original work of authorship. For the purposes
#       of this License, Derivative Works shall not include works that remain
#       separable from, or merely link (or bind by name) to the interfaces of,
#       the Work and Derivative Works thereof.
#
#       "Contribution" shall mean any work of authorship, including
#       the original version of the Work and any modifications or additions
#       to that Work or Derivative Works thereof, that is intentionally
#       submitted to Licensor for inclusion in the Work by the copyright owner
#       or by an individual or Legal Entity authorized to submit on behalf of
#       the copyright owner. For the purposes of this definition, "submitted"
#       means any form of electronic, verbal, or written communication sent
#       to the Licensor or its representatives, including but not limited to
#       communication on electronic mailing lists, source code control systems,
#       and issue tracking systems that are managed by, or on behalf of, the
#       Licensor for the purpose of discussing and improving the Work, but
#       excluding communication that is conspicuously marked or otherwise
#       designated in writing by the copyright owner as "Not a Contribution."
#
#       "Contributor" shall mean Licensor and any individual or Legal Entity
#       on behalf of whom a Contribution has been received by Licensor and
#       subsequently incorporated within the Work.
#
#    2. Grant of Copyright License. Subject to the terms and conditions of
#       this License, each Contributor hereby grants to You a perpetual,
#       worldwide, non-exclusive, no-charge, royalty-free, irrevocable
#       copyright license to reproduce, prepare Derivative Works of,
#       publicly display, publicly perform, sublicense, and distribute the
#       Work and such Derivative Works in Source or Object form.
#
#    3. Grant of Patent License. Subject to the terms and conditions of
#       this License, each Contributor hereby grants to You a perpetual,
#       worldwide, non-exclusive, no-charge, royalty-free, irrevocable
#       (except as stated in this section) patent license to make, have made,
#       use, offer to sell, sell, import, and otherwise transfer the Work,
#       where such license applies only to those patent claims licensable
#       by such Contributor that are necessarily infringed by their
#       Contribution(s) alone or by combination of their Contribution(s)
#       with the Work to which such Contribution(s) was submitted. If You
#       institute patent litigation against any entity (including a
#       cross-claim or counterclaim in a lawsuit) alleging that the Work
#       or a Contribution incorporated within the Work constitutes direct
#       or contributory patent infringement, then any patent licenses
#       granted to You under this License for that Work shall terminate
#       as of the date such litigation is filed.
#
#    4. Redistribution. You may reproduce and distribute copies of the
#       Work or Derivative Works thereof in any medium, with or without
#       modifications, and in Source or Object form, provided that You
#       meet the following conditions:
#
#       (a) You must give any other recipients of the Work or
#           Derivative Works a copy of this License; and
#
#       (b) You must cause any modified files to carry prominent notices
#           stating that You changed the files; and
#
#       (c) You must retain, in the Source form of any Derivative Works
#           that You distribute, all copyright, patent, trademark, and
#           attribution notices from the Source form of the Work,
#           excluding those notices that do not pertain to any part of
#           the Derivative Works; and
#
#       (d) If the Work includes a "NOTICE" text file as part of its
#           distribution, then any Derivative Works that You distribute must
#           include a readable copy of the attribution notices contained
#           within such NOTICE file, excluding those notices that do not
#           pertain to any part of the Derivative Works, in at least one
#           of the following places: within a NOTICE text file distributed
#           as part of the Derivative Works; within the Source form or
#           documentation, if provided along with the Derivative Works; or,
#           within a display generated by the Derivative Works, if and
#           wherever such third-party notices normally appear. The contents
#           of the NOTICE file are for informational purposes only and
#           do not modify the License. You may add Your own attribution
#           notices within Derivative Works that You distribute, alongside
#           or as an addendum to the NOTICE text from the Work, provided
#           that such additional attribution notices cannot be construed
#           as modifying the License.
#
#       You may add Your own copyright statement to Your modifications and
#       may provide additional or different license terms and conditions
#       for use, reproduction, or distribution of Your modifications, or
#       for any such Derivative Works as a whole, provided Your use,
#       reproduction, and distribution of the Work otherwise complies with
#       the conditions stated in this License.
#
#    5. Submission of Contributions. Unless You explicitly state otherwise,
#       any Contribution intentionally submitted for inclusion in the Work
#       by You to the Licensor shall be under the terms and conditions of
#       this License, without any additional terms or conditions.
#       Notwithstanding the above, nothing herein shall supersede or modify
#       the terms of any separate license agreement you may have executed
#       with Licensor regarding such Contributions.
#
#    6. Trademarks. This License does not grant permission to use the trade
#       names, trademarks, service marks, or product names of the Licensor,
#       except as required for reasonable and customary use in describing the
#       origin of the Work and reproducing the content of the NOTICE file.
#
#    7. Disclaimer of Warranty. Unless required by applicable law or
#       agreed to in writing, Licensor provides the Work (and each
#       Contributor provides its Contributions) on an "AS IS" BASIS,
#       WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or
#       implied, including, without limitation, any warranties or conditions
#       of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or FITNESS FOR A
#       PARTICULAR PURPOSE. You are solely responsible for determining the
#       appropriateness of using or redistributing the Work and assume any
#       risks associated with Your exercise of permissions under this License.
#
#    8. Limitation of Liability. In no event and under no legal theory,
#       whether in tort (including negligence), contract, or otherwise,
#       unless required by applicable law (such as deliberate and grossly
#       negligent acts) or agreed to in writing, shall any Contributor be
#       liable to You for damages, including any direct, indirect, special,
#       incidental, or consequential damages of any character arising as a
#       result of this License or out of the use or inability to use the
#       Work (including but not limited to damages for loss of goodwill,
#       work stoppage, computer failure or malfunction, or any and all
#       other commercial damages or losses), even if such Contributor
#       has been advised of the possibility of such damages.
#
#    9. Accepting Warranty or Additional Liability. While redistributing
#       the Work or Derivative Works thereof, You may choose to offer,
#       and charge a fee for, acceptance of support, warranty, indemnity,
#       or other liability obligations and/or rights consistent with this
#       License. However, in accepting such obligations, You may act only
#       on Your own behalf and on Your sole responsibility, not on behalf
#       of any other Contributor, and only if You agree to indemnify,
#       defend, and hold each Contributor harmless for any liability
#       incurred by, or claims asserted against, such Contributor by reason
#       of your accepting any such warranty or additional liability.
#
#    END OF TERMS AND CONDITIONS
#
#    Copyright 2025 Kyant
#
#    Licensed under the Apache License, Version 2.0 (the "License");
#    you may not use this file except in compliance with the License.
#    You may obtain a copy of the License at
#
#        http://www.apache.org/licenses/LICENSE-2.0
#
#    Unless required by applicable law or agreed to in writing, software
#    distributed under the License is distributed on an "AS IS" BASIS,
#    WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
#    See the License for the specific language governing permissions and
#    limitations under the License.
