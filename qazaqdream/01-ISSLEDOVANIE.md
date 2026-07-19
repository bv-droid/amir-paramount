# QAZAQ DREAM — Исследование технологий
## Часть A: сайты с адаптивным видеоконтентом · Часть B: AI-производство фильма

> Состояние индустрии на июль 2026 г. Исследование проведено по 50+ первоисточникам
> (документация, кейс-стади Awwwards, инженерные разборы, прайс-листы).
> Выводы легли в основу ТЗ (`02-TZ.md`) и производственных инструкций раскадровки
> (`03-SCENARIY-RASKADROVKA.md`).

---

# ЧАСТЬ A. Скроллителлинг с адаптивным видео в вебе

## A1. Техники scroll-driven видео/кино

### A1.1. Canvas image-sequence scrubbing («метод Apple») — базовая техника проекта

Пре-рендеренная последовательность кадров (`0001.webp … 0148.webp`) рисуется в `<canvas>`
через `drawImage()`; прогресс скролла маппится на индекс кадра; контейнер пинится
(position: sticky / GSAP pin) на время «проигрывания».

Конкретные цифры (страница Apple AirPods Pro):
- **148 кадров** JPEG, canvas **1158×770 px**;
- те же кадры в WebP — **~1,7 МБ на всю секвенцию** (−90% веса);
- типичный бюджет: 60–150 кадров на сцену; десктоп ~1500–2000 px по ширине,
  мобайл — отдельный набор 750–900 px.

Ключевые практики:
- Предзагрузка: кадр №1 = LCP-элемент; остальные через Promise-пул каскадно
  (сначала каждый N-й кадр — скраб работает сразу, потом «дозаполнение»).
- Декод вне main thread: `createImageBitmap()`, отрисовка в rAF, не в обработчике scroll.
- **Память iOS — главный риск:** Safari лимитирует canvas-память (~384 МБ, iOS 15+);
  превышение — белый канвас/краш. Решения: мобильные секвенции меньшего размера,
  скользящее окно декодированных кадров, освобождение канвасов.
- Форматы: **WebP — дефолт** (баланс размер/скорость декода); AVIF −20–30% веса,
  но декод дороже по CPU — применять точечно.

Источники: [CSS-Tricks: Apple-style scroll animation](https://css-tricks.com/lets-make-one-of-those-fancy-scrolling-animations-used-on-apple-product-pages/) · [разбор AirPods-секвенции](https://ankittrehan2000.medium.com/creating-scroll-animations-similar-to-apples-airpods-pro-page-bc5c1c0814df) · [лимиты canvas-памяти WebKit](https://pqina.nl/blog/total-canvas-memory-use-exceeds-the-maximum-limit/)

### A1.2. `<video>` + currentTime scrubbing — резервная техника

Почему стандартное видео «дёргается» при скрабе: в межкадровом кодировании полными
являются только keyframes; при seek браузер декодирует от ближайшего keyframe →
при дефолтном GOP каждый сдвиг `currentTime` — дорогой seek → статтер.

Решение — **all-intra энкод** (`-g 1`, каждый кадр — keyframe): идеальная плавность,
файл ×3–5. Компромисс — `-g 5…15`.

Браузерные особенности:
- **Safari** — лучший скраб среди браузеров, HEVC (`-tag:v hvc1`) + короткий GOP;
  на iOS нужны `muted playsinline`.
- **Firefox** — MP4 скрабится плохо, нужен **WebM (VP9)**.
- **Chrome** — приемлемо при `-g 1`; `timeupdate` троттлится → позицию задавать
  из rAF-цикла с lerp-интерполяцией `currentTime`.

### A1.3. CSS Scroll-Driven Animations (`animation-timeline`)

- Chrome/Edge 115+ — полная поддержка; Safari 26 (09.2025) — shipped, в 26.4 —
  off-main-thread; **Firefox — до сих пор за флагом**; покрытие ~80%, не Baseline.
- Вывод: годится для параллаксов/прогресс-баров/reveal как облегчённая замена JS
  (через `@supports (animation-timeline: scroll())`), но канвас-секвенции и
  WebGL-камеры всё равно требуют JS.

### A1.4. WebGL / three.js

- Текстурные секвенции + шейдерные переходы; VideoTexture с ловушками (заливка кадра
  в GPU каждый тик; путь `VideoFrame` (WebCodecs) → texture даёт ~5× ускорение аплоада).
- React-стек: `@react-three/fiber` v9 + drei `ScrollControls`; полёт камеры —
  **Theatre.js** (кейфреймленная в GUI камера, воспроизводимая скроллом) или камера
  по `CatmullRomCurve3`-пути.
- [r3f-scroll-rig (14islands)](https://github.com/14islands/r3f-scroll-rig) —
  синхронизация DOM и WebGL при нативном скролле.

### A1.5. GSAP + Lenis — стандартный стек индустрии

- **GSAP теперь полностью бесплатен, включая все бывшие Club-плагины** (SplitText,
  MorphSVG, DrawSVG, ScrollSmoother…): Webflow купил GreenSock, с релиза
  **GSAP 3.13 (30.04.2025)** всё в публичном npm. [gsap.com/blog/3-13](https://gsap.com/blog/3-13/)
- **Lenis 1.3.x** (darkroom.engineering) — плавный скролл; канонический glue:
  `lenis.on('scroll', ScrollTrigger.update)` + `gsap.ticker.add(t => lenis.raf(t*1000))`
  + `gsap.ticker.lagSmoothing(0)`.
- ScrollTrigger `scrub` + `pin` — базис почти всех Awwwards-сайтов.

### A1.6. WebCodecs — покадрово-точный декод (современный путь)

`VideoDecoder` — hardware-accelerated декод без `<video>`: точный контроль кадра.
Поддержка: Chrome/Edge 94+, Safari 16.4+, Firefox 130+ — к 2026 фактически везде.

Библиотеки:
- **[Mediabunny](https://mediabunny.dev/)** — «ffmpeg для браузера»: демакс MP4/WebM →
  `VideoFrame`; TypeScript, zero-dep, де-факто стандарт 2025–2026.
- **[webcodecs-scroll-sync](https://github.com/diffusionstudio/webcodecs-scroll-sync)** —
  специально «видео ↔ позиция скролла»: умный буфер, оптимизация обратной перемотки.
- **[ActiveFrame](https://github.com/activetheory/activeframe)** (Active Theory) —
  бинарный формат `.af` + `setFrame(index)` — боевой инструмент топ-студии.

**Иерархия по надёжности:** canvas-секвенция (максимальная совместимость) →
WebCodecs (лучшее соотношение размер/точность) → `<video>` all-intra (просто, но капризно).

## A2. Адаптивная доставка

- **HLS для hero-видео:** hls.js 1.6.x (Safari играет HLS нативно); правила фона:
  `muted autoplay playsinline loop`, `preload="metadata"`, обязательный poster (=LCP).
- **Responsive-секвенции:** 2–3 набора кадров (desktop@2x 2000px / desktop 1440px /
  mobile 828px); выбор по `matchMedia` + DPR (кап на 2×).
- **Network-aware:** `navigator.connection.effectiveType` / `saveData` — только
  Chrome/Android (Safari/Firefox не поддерживают) → прогрессивное улучшение: при
  `saveData` — статичные постеры вместо секвенций. Плюс `deviceMemory`,
  `hardwareConcurrency` для device-tiering.
- **Ленивая чанк-загрузка:** секвенции по сценам; грузить сцену N+1, когда пользователь
  в сцене N (IntersectionObserver); приоритеты: кадр 1 → каждый 4-й → остальные.
- **CDN (цены на конец 2025):**

| Сервис | Модель | Цена |
|---|---|---|
| Cloudflare Stream | минуты | $5/1000 мин хранения, $1/1000 мин доставки |
| Mux | минуты | ~5–8× дороже Cloudflare; лучшая аналитика |
| **bunny.net** | гигабайты | **$0.005/GB (EU/NA)**, минимум $1/мес — дешевле всех; Optimizer жмёт в WebP/AVIF on-the-fly |

Для статичных кадров-секвенций достаточно обычного CDN с `Cache-Control: immutable`
и HTTP/2/3.

## A3. Перфоманс-бюджеты

Core Web Vitals («good», p75): **LCP ≤ 2,5 с · INP ≤ 200 мс · CLS ≤ 0,1**.
- Hero-кадр — `<img fetchpriority="high">`, не ждать JS.
- Canvas только в rAF; декод в Worker + OffscreenCanvas.
- Фиксированные aspect-ratio контейнеры.

Бюджеты премиум-сайта (консенсус):
- Критический первый экран ≤ 1 МБ; JS-бандл (gsap+lenis+код) ≤ 150–200 КБ gzip;
  three.js добавляет ~150 КБ gzip.
- Одна канвас-секвенция: 1,5–3 МБ WebP (десктоп), ≤ 1 МБ (мобайл).
- Вся страница-путешествие: 8–15 МБ total при lazy-загрузке по сценам.
- **Мобильные фоллбеки:** сокращённый frame count (150 → 60–80), меньшее разрешение,
  либо «статичные keyframe-постеры + кроссфейд».
- **prefers-reduced-motion** (WCAG 2.3.3): при `reduce` — статичные кадры + opacity-фейды,
  без пинов; `animation-duration: 0.01ms` (не 0).

## A4. Референсы (награждённые кинематографичные сайты 2023–2026)

1. **Igloo Inc** (Abeto) — Site of the Year 2024, полный WebGL (Three.js + Svelte + GSAP,
   ассеты Houdini/Blender) — [awwwards.com/sites/igloo-inc](https://www.awwwards.com/sites/igloo-inc)
2. **Lando Norris** (OFF+BRAND) — Site of the Year 2025, кинематографичный скролл,
   Webflow + GSAP — [awwwards.com/sites/lando-norris](https://www.awwwards.com/sites/lando-norris)
3. **Cult of the North** (Unseen) — WebGL scroll-journey, «полёт через мир»
4. **Scout Motors** — SOTD, scroll-scrub видео: внедорожники едут синхронно со скроллом
5. **Bruno Simon portfolio 2025** — Site of the Month 01.2026, игровой WebGL
6. **Active Theory** — авторы ActiveFrame (WebCodecs-скраб в продакшне)
7. **Robert Borghesi (dghez)** — [robertborghesi.is](https://robertborghesi.is/): 7× Awwwards SOTD,
   16× FWA SOTD; лаб-проект [Dracarys](https://dracarys.robertborghesi.is/) — GPGPU-партиклы
8. **Humans & Machines** — [humans-machines.com](https://www.humans-machines.com/): SOTD
   за собственный сайт + серия Honorable Mentions; премиальный design & technology
9. **Apple AirPods Pro / iPhone** — канонический canvas-sequence (148 кадров)
10. **Adidas Annual Report 2024** — скроллителлинг с perf-score 94 (CSS/SVG, без WebGL)
11. **Esimple** — 3D-скроллителлинг «из комнаты в комнату»

Подборки: [awwwards.com/websites/scrolling](https://www.awwwards.com/websites/scrolling/) ·
[коллекция Storytelling](https://www.awwwards.com/awwwards/collections/storytelling/)

## A5. Пайплайн: из фильма — в веб-ассеты

```bash
# H.264 all-intra — максимально плавный скраб <video>
ffmpeg -i input.mov -c:v libx264 -crf 18 -g 1 -pix_fmt yuv420p \
  -movflags +faststart -an output_h264_intra.mp4

# HEVC для Safari (обязателен -tag:v hvc1)
ffmpeg -i input.mov -c:v libx265 -crf 24 -x265-params keyint=1:min-keyint=1 \
  -tag:v hvc1 -pix_fmt yuv420p -movflags +faststart -an output_hevc_intra.mp4

# VP9 WebM для Firefox
ffmpeg -i input.mov -c:v libvpx-vp9 -crf 32 -b:v 0 -g 1 -row-mt 1 -an output_vp9.webm

# Нарезка в кадры для canvas (15 fps достаточно — плавность даёт интерполяция скролла)
ffmpeg -i chapter1.mp4 -vf "fps=15,scale=1920:-2" -c:v libwebp -q:v 80 frames/ch1-%04d.webp
```

- **@squoosh/cli мёртв** → батчи через **sharp** (libvips, ~25× быстрее) или cwebp/avifenc.
- Рендерить в 2× целевого размера, даунскейлить при энкоде.
- Фреймворки: **Astro** (острова анимации, ~90% меньше JS — 0,9 с загрузки против 2,8 с
  у Next-аналога) или Next.js (если R3F). Igloo Inc собран на Svelte —
  фреймворк вторичен, решают ассет-пайплайн и рендер-цикл.

**Итоговый рекомендуемый стек:**
`Lenis 1.3.x + GSAP 3.13 (бесплатно) + canvas WebP-секвенции по главам (мобайл:
сокращённые) → прогрессивное усиление WebCodecs (Mediabunny) → WebGL точечно;
hero-live-видео — HLS; бюджеты LCP ≤ 2,5 с / INP ≤ 200 мс; prefers-reduced-motion фоллбек.`

---

# ЧАСТЬ B. AI-производство фильма

## B1. Генераторы изображений (кейфреймы и стиллы), июль 2026

| Модель | Сильные стороны для проекта | Ограничения |
|---|---|---|
| **Midjourney V8.1** (30.04.2026) | Лучшая кино-эстетика, архитектура, свет/материалы; `--sref`/moodboards «супер-стабильны»; `--hd` — нативные 2K; ×5 быстрее V7 | Слабее Nano Banana Pro в удержании лиц |
| **Google Nano Banana Pro** | **Лучшая консистентность персонажа**: до 14 референсов (оптимум 6), держит лицо/одежду в разных ракурсах — критично для ребёнка-героя | Более «редакционный» вид |
| **FLUX.2 + FLUX.1 Kontext** | Топ-фотореализм; Kontext — правки по инструкции с минимальным дрейфом («та же сцена, время суток другое»); dev — локально, LoRA | Проигрывает NB Pro в face-lock |
| GPT Image 2 | №1 prompt adherence, сложные сцены | Медленный, «глянец» |
| Ideogram v3 | Текст на изображениях | Почти не нужен здесь |
| ~~Imagen 4~~ | — | **Отключается 17.08.2026 — не закладывать** |
| SD 3.5 / ComfyUI | Полный контроль (IPAdapter, ControlNet, LoRA) | Нужны GPU 24 GB+ и компетенции |

**Важно про казахскую фактуру:** по чистому текстовому промту модели дают
стереотипную «усреднённую Азию» (задокументировано Rest of World, 2023). Работать
**только от собственных фото-референсов**: реальные снимки Заилийского Алатау,
аула, казахских лиц, орнаментов, дастархана — через референс-механизмы.

**Важно про Midjourney:** `--cref` несовместим с V7/V8 — вместо него
**Omni Reference `--oref`** (×2 GPU-времени) + `--sref`/`--sw`.

## B2. Генераторы видео (image-to-video), июль 2026

| Модель | Длина | Разрешение | First/last frame | Референсы | Аудио | Цена |
|---|---|---|---|---|---|---|
| **Veo 3.1** | 4/6/8 с; Extend до 140+ с | 1080p, 4K (API) | ✅ | до 4 («ingredients») | ✅ нативное | $0.03–0.40/с; Flow $19.99–249.99/мес |
| **Kling 3.0/Omni** | 3–15 с, мульти-шот 6 планов | до 4K 60fps | ✅ эталонный end-frame | ✅ | ✅ | ~$0.10/с; $6.99–64.99/мес |
| **Runway Gen-4/4.5 + Aleph 2.0** | 5–10 с | 1080p | частично | ✅ сильные | — | $12–76/мес |
| **Luma Ray3** | 5–10 с | 1080p+, HDR | ✅ **до 16 кейфреймов в клипе** | ✅ | — | от $9.99 |
| **Seedance 2.0** (02.2026) | до 15 с, **длинные one-take проезды** | до 2K | ✅ | 9 изобр. + 3 видео | ✅ | fal.ai, недорого |
| Hailuo 2.3 | 6–10 с | 1080p | ✅ | ✅ | — | самый дешёвый для прогонов |
| MJ Video V1 | 5–20 с | 480/720p | из стилла | стилл | — | превиз/аниматик |
| Wan 2.2 (open source) | 5 с | 720p | ✅ FLF2V в ComfyUI | VACE | — | бесплатно локально |
| ~~Sora 2~~ | — | — | — | — | — | **Закрывается (API до 24.09.2026) — исключить** |

**Управление камерой:**
- **Higgsfield** — 50–100+ именованных пресетов (Dolly In, Crane Up, 360 Orbit,
  **FPV Drone** — пролёты сквозь узкие пространства), до 3 движений одновременно,
  выбор «камеры» и оптики — идеален для пролёта долина→аул.
- **Kling 3.0** — понимает кинотермины в тексте («dolly in», «tracking shot», «slow orbit»).
- **Veo 3.1** — камера через промт (официальный prompting-гайд Google); в FLF-связке
  движение выводится из геометрии двух кадров — самый управляемый способ.
- **Seedance 2.0** — «director-level»: непрерывный проезд через несколько пространств
  одним дублем — прямое попадание в задачу «one-shot journey».
- **Runway Aleph 2.0** — новые ракурсы из готового клипа, relight, удаление объектов —
  инструмент «спасения» клипов на посте.

## B3. Консистентность между кадрами

1. **Style bible до генерации:** единый `--sref`-код / moodboard + фиксированный
   «паспорт стиля» в каждом промте (оптика, палитра, зерно).
2. **Персонаж:** пакет 6 референсов (анфас/профиль/¾, рост, эмоции) → Nano Banana Pro
   (90%+ консистентности на батчах при референсах ≥1024px) → стиллы как ingredients
   в Veo / референсы Kling.
3. **LoRA (опционально):** 15–20 одобренных стиллов героя/дома → FLUX LoRA →
   любые ракурсы локально. Комбо «IPAdapter FaceID + LoRA + ControlNet» — самый
   надёжный стек ComfyUI. Оправдано: дом и ребёнок появляются многократно.
4. **Цепочка клипов:** оба кейфрейма каждого клипа — как стиллы; **не извлекать
   деградировавший последний кадр из видео** — кейфрейм стыка генерируется заново
   (Kontext: «та же сцена, камера ближе») и служит концом клипа N и началом N+1.
5. **Апскейл:** стиллы — **Magnific**, видео — **Topaz Video AI** (4K, темпоральная
   согласованность, интерполяция до 48/60 fps — пригодится для скраба).

## B4. Пайплайн фильма 2–3 мин с эффектом «одного кадра»

**Этап 0 — Препродакшн (1–2 нед.):** бит-лист (2:30 ≈ 18–24 клипа по 6–10 с);
сбор реальных референсов; style bible; аниматик из стиллов (MJ Video) под музыку.

**Этап 1 — Кейфреймы:** ~25–30 мастер-стиллов (по одному на границу клипа);
MJ V8.1 `--hd` для пейзажей/архитектуры, NB Pro для сцен с ребёнком, Kontext для
вариаций. Правило соседних кейфреймов: шаг «средний план → ближний», не
«общий → сверхкрупный» — иначе интерполяция рвётся. Детализация — Magnific.

**Этап 2 — Видео:** пары кейфреймов → Veo 3.1 (FLF + ingredients) или Kling 3.0;
**бюджет дублей ×5**. Звук Veo — как temp-track. Спасение клипов — Runway Aleph.

**Этап 3 — Переходы:**
- **Сквозь акварель:** кейфрейм А = макро акварели, кейфрейм Б = фотореал в той же
  композиции; параллельно — акварельная версия городского кадра через Kontext restyle
  («перерисуй в акварель») — морф между двумя версиями одной композиции надёжнее.
  Инструмент: Luma Ray3 Multi-Keyframe или Veo FLF.
- **Wipe через объекты:** проёмы, стволы, пар от казана прячут стык (классика однокадровости).
- **Морф-каты:** DaVinci Resolve Smooth Cut (optical flow, 6–12 кадров); AE — фактура
  бумаги/подтёки поверх переходов; speed-ramp склеивает разнотемповые клипы.

**Этап 4 — Финиш:** Topaz (единый 4K + 48/60 fps + унификация зерна) → один LUT на
весь фильм в Resolve (самый дешёвый «клей» консистентности) → сквозная музыка без
пауз на стыках (звук важнее картинки для иллюзии одного кадра).

**Бюджет-ориентир инструментов на проект: $500–1000**
(Veo: ~150 с ×5 дублей ≈ $75–300; MJ Pro $60/мес; Kling Pro ~$35/мес; Topaz $299 разово).

## B5. Из фильма — в скролл-ассеты

- Частота кадров для скраба: **12–15 fps** экстракции достаточно (плавность даёт
  интерполяция скролла). 2:30 при 15 fps ≈ 2250 кадров — поэтому делить на
  **главы-секции по 5–10 с** (≤150 кадров каждая) с ленивой подгрузкой.
- WebP q80: 150 кадров ≈ <8 МБ (против 40+ МБ PNG).
- Хронометраж скролла: ~100–150 vh на главу; «остановки» (дом, дастархан) —
  hold-секции с текстом.

---

# Сводный вывод

| Слой | Решение |
|---|---|
| Стиллы | Midjourney V8.1 (стиль/пейзаж/архитектура) + Nano Banana Pro (герои) + FLUX Kontext (вариации сцен) + Magnific |
| Видео | Veo 3.1 (основа) + Kling 3.0 (end-frame, динамика) + Seedance 2.0 (one-take проезды) + Higgsfield (FPV) + Runway Aleph (ремонт) |
| Консистентность | единый sref + референс-пакеты + перегенерация кейфреймов стыков + опц. FLUX LoRA |
| Пост | Resolve (Smooth Cut, грейд, один LUT) + AE (акварельный композитинг) + Topaz |
| Веб | Astro + GSAP 3.13 + Lenis + canvas WebP-секвенции по главам + WebCodecs (Mediabunny) как усиление + prefers-reduced-motion фоллбек |
| Доставка | bunny.net / Cloudflare CDN, immutable-кэш, network-aware деградация |

Полные списки первоисточников — в отчётах исследования (ссылки инлайн по тексту выше).
