# QAZAQ DREAM — Сценарий фильма-путешествия
## Полный сценарий, раскадровка, промты и производственные инструкции

> Фильм-манифест. Не реклама. Идеология новой жизни.
> Хронометраж: **2 мин 40 сек** (16 кадров-сцен). На сайте фильм управляется скроллом:
> зритель сам «едет» камерой через историю. Автономная версия (для показов и соцсетей)
> монтируется из тех же клипов со звуком.

---

## 1. Логлайн и идея

**Логлайн.** Ребёнок в ауле у подножия гор рисует акварелью дом своей мечты. Мы проходим
сквозь рисунок — в город, где эта мечта ищется, чертится, строится и наконец обретает
стены, свет и террасу, за которой собираются соседи. А за столом сидит ребёнок — и рисует
юрту. Мечта не кончается. Она передаётся.

**Идея.** Дом — это не квадратные метры. Дом — это продолжение шанырака. Казах никогда
не был «бездомным кочевником»: юрта — совершенный дом, собираемый за час, а зимовки-қыстау —
первые сёла оседлости. QazaqDream — следующий шаг того же пути: от войлока к бетону,
от кереге к каркасу, от шанырака над головой — к небу над террасой. Идеология для
госслужащего нового Казахстана: **служишь стране — страна строит тебе дом; строишь дом —
строишь страну.**

**Драматургический принцип (школа Дона Херцфельдта).** Минимум событий — максимум смысла.
Одна непрерывная линия взгляда, никакого монтажного шума. Эмоция собирается из простых,
почти наивных образов (кисточка, вода в стакане, дым над крышей), а финал замыкает кольцо:
последний кадр — это первый кадр, увиденный заново. Зритель не «досмотрел фильм», а
**прожил один оборот мечты** и понял, что оборотов — бесконечно.

**Структура кольца:**

```
ГОРЫ → АУЛ → РЕБЁНОК РИСУЕТ ДОМ → [сквозь рисунок] → ГОРОД → ПОИСК →
КОНЦЕПТ → ЧЕРТЁЖ → СТРОЙКА → ИНТЕРЬЕР → ТЕРРАСА → ДАСТАРХАН →
РЕБЁНОК РИСУЕТ ЮРТУ → [сквозь рисунок] → ГОРЫ (= кадр 1, на рассвете нового дня)
```

---

## 2. Культурно-символический слой

Каждый акт несёт слой смысла, не проговариваемый словами — только образами.
(Опора: этнография жилища М. Муканова, история оседлости Х. Аргынбаева,
символика и верования А. Толеубаева.)

| Символ | Где в фильме | Смысл |
|---|---|---|
| **Шанырақ** (навершие юрты, крест кульдреуша) | Кадры 3, 12, 14, 16: дымовое кольцо юрты; потолочный световой фонарь дома повторяет шанырак; финальный рисунок ребёнка | Очаг, преемственность поколений, «шаңырағың биік болсын» — «пусть твой шанырак будет высоким». Дом мечты не отменяет юрту — он её наследует |
| **Босаға** (порог) | Кадр 11: вход в дом | Порог — граница миров; через него не здороваются, на него не наступают. Камера ПЕРЕСЕКАЕТ порог плавно, с секундной паузой — знак уважения |
| **Төр** (почётное место напротив входа) | Кадры 12, 14: гостиная, место аксакала за дастарханом | Иерархия уважения. Дедушку сажаем на төр — спиной к горам, лицом к входу |
| **Керегe / уық** (решётка и купольные жерди юрты) | Кадр 3 (юрта в ауле), кадр 9 (каркас дома на стройке) | Визуальная рифма: стальной каркас дома = кереге. Стройка снята так, чтобы каркас читался как разворачиваемая решётка |
| **Ою-өрнек «қошқар мүйіз»** (бараний рог) | Ковры аула (кадр 3), тень перил террасы (кадр 13), орнаментальная линия прогресс-бара на сайте | Благополучие, достаток. В UI сайта — единственный орнамент, тонкой линией |
| **Ақ** (белое: молоко, кошма, снег вершин) | Кадры 1, 3, 13 | Чистота пути, благословение. Белая скатерть дастархана = белая кошма = снег Алатау |
| **Көк** (небесно-синий, Көк Тәңірі) | Небо во всех натурных кадрах, акварель ребёнка | Небо — общая крыша. Купол юрты — модель неба; световой фонарь дома — тоже |
| **Дастархан** | Кадры 13–14 | Не «ужин», а институт: гостеприимство как форма богатства. Изобилие показываем щедро, но без глянца |
| **Вода / река** | Кадры 1–2 (горная река ведёт камеру к аулу) | Путь, жизнь, направление движения. Река — природный «скролл», указывающий дорогу |

**Историческая рифма (Аргынбаев).** В кадре 3 среди дворов аула стоят и юрта, и саманный
дом с плоской крышей, и современный дом из газоблока — три эпохи жилища живут в одном
дворе. Это не декорация, это тезис: оседлость — не разрыв традиции, а её форма.

---

## 3. Стилевая библия (Style Bible)

Всё генерируется в едином стиле. Эти блоки — **обязательный префикс/суффикс каждого промта**.

### 3.1. Базовый стиль `[STYLE]`

```
Cinematic film still, anamorphic 2.39:1, shot on ARRI Alexa 65 with vintage
Panavision glass, subtle halation and fine film grain. Natural Central Asian
light: high-altitude clarity, soft volumetric haze in valleys. Color palette:
warm sand #D8CBB8, sage #7F8B85, deep basalt #2A2E2C, off-white #F2EEE7,
sky cerulean reserved for sky and watercolor only. Restrained, documentary
poetry — Terrence Malick meets Sergey Dvortsevoy. Real, lived-in textures:
felt, wool, clay, timber, raw concrete. No oversaturation, no HDR, no lens
flare, no fantasy elements, no text, no watermark.
```

### 3.2. Негативный промт `[NEG]`

```
--no cartoon, anime, illustration style (кроме акварельных кадров), plastic skin,
extra fingers, deformed hands, oversharpened, neon colors, lens flare, HDR look,
stock photo posing, modern billboards, latin/cyrillic signage, watermark, text
```

### 3.3. Сеттинг `[WORLD]`

```
Setting: foothills of Trans-Ili Alatau, southeastern Kazakhstan. Snow-capped
ridge on horizon. Kazakh aul: whitewashed adobe and gasblock houses with
low brick fences, one white yurt with patterned felt bands, poplars, apple
trees, a cold mountain stream. People: Kazakh families, warm weathered faces,
everyday modern-rural clothing with occasional traditional elements
(kimeshek on grandmother, taqiya cap on boy). Season: late summer, apples ripe.
```

### 3.4. Персонажи (референс-пакет консистентности)

| Персонаж | Описание для промтов `[CHAR-…]` | Как держать консистентность |
|---|---|---|
| **АМИР**, 7 лет | `[CHAR-BOY]: Kazakh boy, 7 years old, round sun-tanned face, bright dark eyes, short black hair, small taqiya cap, oversized grey knit sweater with rolled sleeves, paint-stained fingers` | Сгенерировать 8–10 портретов (от реальных фото-референсов казахских лиц — генераторы по чистому тексту дают «усреднённую Азию»), отобрать 6 канонических ракурсов → пакет референсов: Nano Banana Pro (до 14 реф-изображений, лучший face-lock), MJ `--oref`, «ingredients» Veo 3.1, элементы Kling во всех кадрах с ним |
| **АЖЕ** (бабушка) | `[CHAR-AZHE]: Kazakh grandmother in white kimeshek headdress, kind wrinkled face, velvet vest over dress` | Появляется в 2 кадрах — достаточно style-ref + один reference-портрет |
| **АМИР-ВЗРОСЛЫЙ**, 34 года | `[CHAR-MAN]: Kazakh man, 34, calm confident face, echoes of the boy's features, smart-casual: white shirt, no tie` | Генерировать из канонического портрета мальчика через age-progression (FLUX Kontext: "same person aged 34") |
| **ДОМ МЕЧТЫ** | `[CHAR-HOUSE]: two-storey modern Kazakh family house from client's concept sketches: clean cubic volumes, warm sand-tone brick and timber screens, deep terrace facing the mountains, round skylight lantern over the hall referencing a yurt shanyraq` | **Главный «персонаж».** Собрать референс-борд из эскизов заказчика; все кадры дома генерировать с этими эскизами как image-reference. Круглый световой фонарь — обязательная деталь во всех кадрах |
| **АКВАРЕЛЬ** | `[WATERCOLOR]: children's watercolor painting, naive confident brushstrokes, wet-on-wet blooms, visible paper texture, palette: cerulean sky, sand-yellow house, green garden` | Нарисовать/сгенерировать ОДИН канонический рисунок дома и ОДИН рисунок юрты — они появляются в 6 кадрах и обязаны совпадать пиксельно (использовать как ассет, не перегенерировать) |

### 3.5. Правило света (сквозная дуга)

Свет рассказывает время одного дня — и одной жизни:
- Акт I (аул): **утро**, холодный чистый свет, длинные тени на восток.
- Акт II (город/стройка): **день**, высокое ровное солнце, рабочий свет.
- Акт III (дом/дастархан): **золотой час → синий час**, тёплые окна.
- Финал-кольцо: **рассвет следующего дня** — тот же кадр 1, но свет уже новый.

---

## 4. РАСКАДРОВКА

Обозначения: **ДЛН** — дальний план, **ОБЩ** — общий, **СРД** — средний, **КРП** — крупный,
**ДТЛ** — деталь. Скролл-хронометраж указан в «экранах» скролла (1 экран ≈ 100vh).

Каждый кадр = один сгенерированный видеоклип 5–10 сек (или стилл + параллакс).
Техника генерации: **стилл-кадр (keyframe) → image-to-video**. Последний кадр клипа N
= первый кадр клипа N+1 (передача по first/last frame) — так собирается «бесшовный полёт».

---

### ◼ КАДР 01 — «Долина» (пролог)
**Хронометраж:** 10 сек · **Скролл:** 1,5 экрана · **План:** ДЛН → медленный dolly-in
**Действие:** Рассветная долина Заилийского Алатау. Снежный хребет, под ним — зелёная
долина, горная река серебряной нитью уходит к предгорью. Тишина. Далеко-далеко, у изгиба
реки — крошечный аул, над ним первые дымки. Камера медленно плывёт вперёд и чуть вниз,
«вдоль реки».
**Звук (автономная версия):** ветер, река, далёкий домбровый флажолет — одна нота.
**Титр (на сайте, появляется на 0.3–0.6 скролла):** «Каждая мечта где-то начинается».

**ПРОМТ — стилл (Midjourney V8.1 / FLUX.2):**
```
[STYLE] [WORLD] Aerial wide establishing shot at dawn: vast green mountain
valley beneath snow-capped Trans-Ili Alatau ridge, a silver mountain river
winding toward distant foothills, a tiny Kazakh aul with thin smoke plumes
far below near the river bend, first golden light hitting only the peaks,
valley still in cool blue shadow, soft volumetric haze --ar 21:9 [NEG]
```
**ПРОМТ — видео (Kling 3.0 / Veo 3.1, image-to-video):**
```
Slow cinematic aerial dolly forward and slightly descending, following the
river toward the distant village. Constant gentle speed, no shake, no zoom
bursts. Mist drifts slowly, smoke plumes rise, light on peaks warms slightly.
10 seconds, no cuts.
```
**Инструкция:** Генерировать 4–6 вариантов стилла, выбрать с самой читаемой «дорогой»
реки (река должна вести взгляд к аулу — это природный указатель скролла). В видео задать
камеру `dolly in, descend` (Kling: Camera Control → Forward+Down; Veo: описанием).
Сохранить **последний кадр** клипа — он референс для кадра 02.

---

### ◼ КАДР 02 — «Приближение к аулу»
**Хронометраж:** 10 сек · **Скролл:** 1,5 экрана · **План:** ДЛН → ОБЩ, продолжение полёта
**Действие:** Камера снижается вдоль реки: ближе — уже видны тополя, сады, крыши, белая
юрта у крайнего двора, лошади у воды. Аул «вырастает» из долины. Полёт замедляется,
нацеливаясь на один двор на краю аула.
**Титр:** «Аул у подножия гор. Здесь живёт семья».

**ПРОМТ — стилл:**
```
[STYLE] [WORLD] Low aerial shot descending toward a Kazakh aul in the
foothills at morning: whitewashed houses with low brick fences, tall poplars,
apple orchards, one white yurt with ornamented felt bands beside a courtyard,
horses drinking from the mountain stream, smoke from chimneys, snow ridge
towering behind --ar 21:9 [NEG]
```
**ПРОМТ — видео:**
```
Continuation of a single drone journey: smooth descent and deceleration toward
one courtyard at the edge of the village, FPV-style but calm and stable,
horses raise heads as camera passes the stream, smoke drifts. 10 seconds.
```
**Инструкция:** Стартовый кадр = последний кадр клипа 01 (image-to-video с first-frame).
Если генератор ломает геометрию аула — сгенерировать целевой стилл «аул сверху» отдельно
и использовать режим first+last frame (Kling поддерживает оба ключевых кадра).
Проверить: юрта обязана быть в кадре — она нужна в кадре 03.

---

### ◼ КАДР 03 — «Жизнь кипит» (симфония аула)
**Хронометраж:** 15 сек (3 клипа по 5 сек) · **Скролл:** 2 экрана · **План:** серия СРД/ДТЛ
**Действие:** Камера на высоте человеческого роста плывёт через двор — одним движением,
как гость, которого ведут. Триптих деталей:
   a) Аже раскатывает тесто, стопка баурсаков, пар от казана; на стене — ковёр с
      орнаментом қошқар мүйіз;
   b) отец с соседом поднимают на место жердь-уық юрты (юрта живёт, ей пользуются);
      мальчишки гонят велосипед, куры, собака;
   c) через открытую дверь юрты — вверх на шанырак: крест кульдреуша, кольцо света.
**Титр:** «Жизнь здесь умеет всё делать вместе».

**ПРОМТ — стилл (a):**
```
[STYLE] [WORLD] Morning courtyard scene: Kazakh grandmother [CHAR-AZHE]
rolling dough on a low round table, golden baursaks piled on a platter, steam
from a kazan cauldron, carpet with qoshqar-muiz ram-horn ornament airing on
the fence, apples in a bowl, morning light raking across --ar 21:9 [NEG]
```
**ПРОМТ — стилл (b):**
```
[STYLE] [WORLD] Two Kazakh men setting a curved uyq roof-pole of a white
yurt into place, lattice kerege wall visible, patterned tent bands, boys
racing one bicycle past them, a dog trotting, chickens scattering, dust in
sunbeams --ar 21:9 [NEG]
```
**ПРОМТ — стилл (c):**
```
[STYLE] [WORLD] View from inside a yurt looking straight up at the shanyraq:
crossed kuldreush beams inside the smoke ring, radial uyq poles like sun
rays, ring of blue sky and light above, felt and woven bands framing --ar 4:5 [NEG]
```
**ПРОМТ — видео (общий для серии):**
```
Handheld-smooth gimbal walk through the courtyard at chest height, one
continuous move left-to-right; people continue their actions naturally,
steam and dust drift; final tilt up through the yurt door to the shanyraq
light ring. Each clip 5 seconds, gentle constant motion, no cuts inside clip.
```
**Инструкция:** Это «сердце» акта I — сюда самый большой бюджет попыток. Руки/тесто/спицы
велосипеда — зоны риска: генерировать по 8–10 дублей, безжалостно отбраковывать артефакты
рук. Кадр (c) вертикальный — на сайте он встаёт в момент «взгляда вверх» (скролл
поворачивает камеру в зенит), и его круг света — **рифма к световому фонарю дома в кадре 11**.

---

### ◼ КАДР 04 — «Ребёнок рисует» (первый ключ фильма)
**Хронометраж:** 10 сек · **Скролл:** 1,5 экрана · **План:** СРД → КРП → ДТЛ
**Действие:** Веранда. АМИР (7) лежит на животе на кошме, перед ним альбом. Стакан с
мутной от краски водой, коробка акварели. Он рисует ДОМ: два этажа, большие окна,
терраса, над домом — синее-синее небо. Высунул язык от усердия. Камера медленно
наезжает через плечо — рисунок занимает всё больше кадра. Капля воды с кисточки падает
на бумагу, синее небо расплывается цветком.
**Титр:** «Мечта всегда сначала — рисунок».

**ПРОМТ — стилл:**
```
[STYLE] [WORLD] [CHAR-BOY] lying on his stomach on a felt rug on a wooden
veranda, drawing with watercolors in an album: [WATERCOLOR] a two-storey
house with big windows and a terrace under a huge cerulean sky. A glass of
paint-clouded water, a tin watercolor box, brush in his hand, tongue out in
concentration. Over-the-shoulder composition, the painting fills the lower
third, morning light --ar 21:9 [NEG]
```
**ПРОМТ — видео:**
```
Slow push-in over the boy's shoulder toward the watercolor painting; his
brush adds a stroke; a single water drop falls from the brush onto the paper
and the wet cerulean sky blooms outward. Camera keeps closing until the
painting fills 80% of frame. 10 seconds.
```
**Инструкция:** КРИТИЧЕСКИ ВАЖНО: рисунок в кадре — это канонический ассет `[WATERCOLOR]`
(см. 3.4). Сначала создать сам рисунок (реально нарисовать акварелью и отсканировать —
дешевле и достовернее, чем генерировать), затем вкомпоновать его référence'ом в промт
(image prompt / FLUX Kontext «insert this painting into scene»). Капля-клякса — точка
перехода: её «цветение» продолжится в кадре 05.

---

### ◼ КАДР 05 — «Сквозь рисунок» (переход I: акварель → город)
**Хронометраж:** 8 сек · **Скролл:** 1 экран (быстрый) · **План:** ДТЛ, полёт внутрь
**Действие:** Камера входит В рисунок. Бумажная фактура растёт, мазки становятся
ландшафтом: акварельное небо — настоящим небом, жёлтый мазок дома — силуэтами городских
крыш. Акварельный мир на 2 секунды оживает (мазки колышутся, как трава), потом краска
«проявляется» в фотореальность — и мы уже летим над городом. Матч-кат по цвету неба.
**Титр:** нет (переход должен быть чистым).

**ПРОМТ — стилл (промежуточная фаза, акварельный мир):**
```
Living watercolor world seen from inside the painting: paper grain like
terrain, wet-on-wet cerulean sky with blooming pigment clouds, naive
brushstroke houses on the horizon, brush hairs' texture in strokes, light
glowing through the paper --ar 21:9 --no photorealism [NEG]
```
**ПРОМТ — видео:**
```
Camera flies INTO the watercolor painting: paper texture passes like ground
fog, brushstrokes sway gently, pigment clouds part; then the watercolor
gradually resolves into a photorealistic aerial city view with the same
color composition, seamless morph, no cut. 8 seconds.
```
**Инструкция:** Самый техничный переход. Надёжный способ: сгенерировать ДВА клипа —
(а) полёт в акварель (start-frame: макро рисунка), (б) фотореальный пролёт к городу
(кадр 06), — и свести их в AE/Resolve диззолвом по совпадающей цветовой композиции +
displacement по фактуре бумаги. Морф одним генератором (Kling first/last frame:
first = акварель, last = фотореал города) пробовать, но иметь монтажный план Б.
На сайте этот кадр — «шов» между главами: скорость скролла здесь ускорена (меньше
кадров на пиксель), чтобы переход ощущался как «провал сквозь».

---

### ◼ КАДР 06 — «Город» (акт II открывается)
**Хронометраж:** 10 сек · **Скролл:** 1,5 экрана · **План:** ОБЩ с воздуха → спуск к улице
**Действие:** Город (собирательный: новые районы Астаны/Алматы у гор). Камера снижается
к частному сектору: ровные улицы, **небольшие кирпичные дома, невысокие кирпичные заборы**,
машины у ворот, дети на улице. Обычная, достойная, но тесноватая жизнь. Взрослый АМИР (34)
идёт по улице — камера пристраивается за ним. Он смотрит на дома — ищет глазами что-то.
**Титр:** «Мы выросли. Мечта — нет. Она ждала».

**ПРОМТ — стилл:**
```
[STYLE] Aerial descending view of a residential district in a modern Kazakh
city near mountains: orderly streets of small one-storey brick houses with
low brick fences, poplar lines, cars by the gates, kids playing, midday even
light; snow ridge visible far beyond the rooftops --ar 21:9 [NEG]
```
**ПРОМТ — видео:**
```
Aerial descent gliding forward over rooftops, then settling to street level
behind a walking man [CHAR-MAN]; steady follow shot along the brick fences,
his head turning slightly, scanning the houses. 10 seconds, one move.
```
**Инструкция:** Улица — это «рельса» скролла акта II: движение камеры строго вдоль улицы,
чтобы скролл читался как езда. Заборы и дома генерировать с реальных референс-фото
пригородов Астаны (подложить в image-prompt) — узнаваемость среды важнее красивости.
`[CHAR-MAN]` вводится со спины/полупрофиля — так проще держать консистентность лица.

---

### ◼ КАДР 07 — «Поиск» (проезд вдоль домов)
**Хронометраж:** 10 сек · **Скролл:** 1,5 экрана · **План:** СРД, тревеллинг вдоль улицы
**Действие:** Камера едет вдоль заборов (скролл = движение). Дома листаются, как варианты:
добротные, но не те. В окнах — чужая жизнь. АМИР-взрослый на ходу разворачивает старый
альбомный лист — ТОТ САМЫЙ детский рисунок (потёртый на сгибах). Смотрит на рисунок,
на дома, снова на рисунок.
**Титр:** «Дом мечты — это не “какой-нибудь”. Это тот самый».

**ПРОМТ — стилл:**
```
[STYLE] Street-level tracking view along low brick fences and modest brick
houses, gates one after another like a catalogue; in foreground [CHAR-MAN]
walking, holding an old creased watercolor painting of a house
([WATERCOLOR], worn fold lines), comparing it against the street --ar 21:9 [NEG]
```
**ПРОМТ — видео:**
```
Lateral tracking shot moving with the walking man, fences and gates sliding
by rhythmically; he unfolds the old children's watercolor, looks at it, looks
up at houses, back at the painting. Constant walking speed. 10 seconds.
```
**Инструкция:** Ритм заборов = ритм скролла: на сайте каждый «пролетающий» забор может
триггерить короткую текстовую плашку (тезисы идеологии — см. ТЗ, глава «Контент»).
Рисунок в руках — снова канонический ассет, добавить износ («worn, creased fold lines»)
через FLUX Kontext edit, НЕ перегенерацией.

---

### ◼ КАДР 08 — «Проявление» (дом мечты возникает)
**Хронометраж:** 10 сек · **Скролл:** 1,5 экрана · **План:** СРД → ОБЩ, разворот камеры
**Действие:** Улица кончается пустырём у реки — и вдруг над пустырём **из акварельных
мазков** сгущается ОН: дом с рисунка, но взрослый, настоящий концепт — `[CHAR-HOUSE]`.
Сначала полупрозрачные цветные мазки в воздухе (как рисунок ребёнка, наложенный на
пейзаж), мазки густеют, находят прямые линии…
**Титр:** «Сначала мечту видно только тебе».

**ПРОМТ — стилл (фаза 1, акварельный призрак):**
```
[STYLE] Empty riverside plot at the end of the street, mountains beyond;
translucent watercolor apparition of a modern two-storey house [CHAR-HOUSE]
hovering over the plot, naive cerulean-and-sand brushstrokes half-dissolved
in air, matching the child's painting, real world crisp behind it --ar 21:9 [NEG]
```
**ПРОМТ — видео:**
```
Camera slowly arcs around the man standing before the empty plot; in the air
the watercolor house apparition condenses stroke by stroke, edges finding
straight lines, colors settling. 10 seconds, reverent pace.
```
**Инструкция:** Фаза «мазки в воздухе» — комбинированная: чистый пейзаж (фон) + акварельный
дом на прозрачном фоне (сгенерировать отдельно по эскизам заказчика в стиле `[WATERCOLOR]`)
+ композитинг в AE с turbulent displace. Генераторы плохо держат «полупрозрачную акварель
в фотореале» одним промтом — слоёный композитинг надёжнее и даёт контроль скролла
(на сайте прозрачность мазков можно привязать к скроллу напрямую).

---

### ◼ КАДР 09 — «Чертёж» (мечта становится проектом)
**Хронометраж:** 8 сек · **Скролл:** 1 экран · **План:** ОБЩ, статичная камера + трансформация
**Действие:** Акварельный дом «прошивается» чертежом: поверх мазков проявляются белые
линии — оси, размеры, сечения, штампы. Мазки гаснут, остаётся светящийся каркас чертежа
в воздухе над пустырём. Линии опускаются на землю — разметка фундамента. АМИР-взрослый
уже не один: рядом инженер с планшетом, колышки, шнурка.
**Титр:** «Потом мечта обретает размер. И смету».

**ПРОМТ — стилл:**
```
[STYLE] The watercolor house apparition over the plot now overlaid with
precise glowing white blueprint linework: axes, dimension lines, section
marks, floor plates; brushstrokes fading, wireframe strengthening; below,
survey stakes and string lines on bare ground, an engineer with a tablet
beside [CHAR-MAN] --ar 21:9 [NEG]
```
**ПРОМТ — видео:**
```
Static camera; blueprint lines draw themselves across the watercolor house,
watercolor dissolves, wireframe house remains; lines rain down and become
survey stakes and string on the ground. 8 seconds.
```
**Инструкция:** Чертёжные линии — НЕ генерировать: взять реальные чертежи эскизного
проекта заказчика, обвести в вектор и анимировать line-draw в AE поверх сгенерированного
фона. На сайте это самый интерактивный кадр: линии рисуются процентом скролла (SVG
stroke-dashoffset поверх видеослоя) — дешёвый и очень «дорогой» на вид приём.

---

### ◼ КАДР 10 — «Стройка» (рост)
**Хронометраж:** 12 сек · **Скролл:** 1,5 экрана · **План:** ОБЩ, таймлапс + орбита
**Действие:** Таймлапс со спокойной орбитой камеры: фундамент → каркас (стальная решётка
читается как кереге юрты — рифма!) → перекрытия → стены из тёплого кирпича → тимбер-экраны
→ круглый световой фонарь венчает холл, как шанырак. Строители — реальные, живые: сварка
искрит, панели плывут на стропах. Горы всё время в кадре за домом.
**Титр:** «Дом строится так же, как страна: по этапам, честно, всерьёз».

**ПРОМТ — стилл (серия из 4 фаз, единый ракурс):**
```
[STYLE] Construction of [CHAR-HOUSE] on the riverside plot, mountains behind,
SAME three-quarter camera angle for all phases:
phase 1 — concrete foundation slab, rebar, formwork;
phase 2 — steel and timber frame skeleton resembling a yurt kerege lattice;
phase 3 — sand-tone brick walls rising, window openings, crane lifting panel;
phase 4 — completed house with timber screens and round skylight lantern,
workers at finishing tasks --ar 21:9 [NEG]
```
**ПРОМТ — видео:**
```
Slow orbital timelapse around the construction site: the house assembles
through foundation, frame, walls, roof with round skylight; clouds streak,
crane rotates, welding sparks; mountains constant behind. 12 seconds.
```
**Инструкция:** Надёжный путь: 4 фазовых стилла С ОДНОГО РАКУРСА (генерировать фазу 2 из
фазы 1 через image-edit «same scene, next construction stage» — FLUX Kontext / MJ editor),
затем видео-морфы между фазами (Kling first/last frame: фаза N → фаза N+1, 3 сек каждый)
и склейка. Полный таймлапс одним промтом генераторы пока делают грязно. Каркас фазы 2
обязан визуально рифмоваться с кереге — при отборе дублей это главный критерий.

---

### ◼ КАДР 11 — «Порог» (переход III: внутрь дома)
**Хронометраж:** 8 сек · **Скролл:** 1 экран · **План:** СРД, стедикам от первого лица
**Действие:** Готовый дом, вечереет. Камера подходит к двери, — **секундная пауза на
босаға** (порог пересекаем с уважением), — дверь открывается внутрь, и нас встречает
холл: тёплый свет, и сверху — круглый световой фонарь, сквозь который видно небо.
Камера поднимает взгляд: **шанырак**. Только теперь — стеклянный.
**Титр:** «Босаға. Входим с уважением».

**ПРОМТ — стилл:**
```
[STYLE] First-person approach to the front door of [CHAR-HOUSE] at golden
hour; door opens into a warm double-height hall crowned by a round glass
skylight lantern with radial timber mullions echoing a yurt shanyraq, sky
visible through it, warm interior light meeting cool evening light --ar 21:9 [NEG]
```
**ПРОМТ — видео:**
```
Steadicam POV: slow approach to the door, one-second hold at the threshold,
door swings open, camera crosses inside and tilts up to the round skylight;
radial timber mullions against the evening sky. 8 seconds, continuous.
```
**Инструкция:** Интерьеры генерировать по эскизам внутренних пространств заказчика
(image-reference обязательно). Взгляд-вверх на фонарь — прямой матч-кат с кадром 03(c)
(шанырак юрты): выдержать одинаковую центральную композицию круга — на сайте между ними
может быть даже прямой «flash-match» (наплыв кадра 03c на 200 мс). Это главная
визуальная рифма фильма — проверять по наложению кадров.

---

### ◼ КАДР 12 — «Комнаты» (путешествие по дому)
**Хронометраж:** 12 сек · **Скролл:** 2 экрана · **План:** непрерывный стедикам-проход
**Действие:** Одно движение камеры сквозь дом: холл → гостиная (на почётной стене — тот
самый детский рисунок в раме; на полке — домбра и современные книги) → кухня, где пахнет
пловом (пар!) → лестница, детская с недорисованным рисунком на столе → коридор к светящейся
стеклянной двери террасы. За окнами — синеющие горы. Всюду следы жизни, не шоурум:
тапочки, яблоки в вазе, брошенный на кресле плед.
**Титр:** «Дом — это не квадратные метры. Это где тебя ждут».

**ПРОМТ — стилл (серия, единый интерьерный стиль):**
```
[STYLE] Interior journey stills of [CHAR-HOUSE], lived-in premium family
home, warm timber + raw concrete + felt textiles, qoshqar-muiz ornament as
subtle relief on one wall:
(a) living hall: the framed old children's watercolor on the place of honor
wall, dombra on a shelf among books, low wide sofa;
(b) kitchen: steam over a kazan, plov being finished, apples in a bowl;
(c) child's room: desk with unfinished drawing, scattered pencils;
(d) corridor toward a glowing glass terrace door, dusk mountains outside
--ar 21:9 [NEG]
```
**ПРОМТ — видео:**
```
One continuous steadicam glide through the house: hall → living room (pause
half-second on the framed watercolor) → kitchen with drifting steam →
staircase → corridor, ending pushed against the glowing terrace door. 12
seconds, no cuts, constant gentle speed.
```
**Инструкция:** Непрерывность прохода собирается из 3–4 клипов по 4–5 сек с передачей
first/last frame; стыки прятать в дверных проёмах (кадр темнеет на полсекунды в проёме —
классический шов). Рама с детским рисунком — снова канонический ассет `[WATERCOLOR]`,
вкомпонованный в стилл до анимации. Пар на кухне и закатный свет — главные «продавцы»
тепла: не жалеть дублей.

---

### ◼ КАДР 13 — «Терраса» (выдох)
**Хронометраж:** 8 сек · **Скролл:** 1 экран · **План:** СРД → ОБЩ, выход в ширь
**Действие:** Стеклянная дверь уходит в сторону — и кадр РАСПАХИВАЕТСЯ: глубокая терраса,
за ней — долина и горы в закатном золоте. На террасе накрыт длинный дастархан: белая
скатерть (белая, как кошма, как снег вершин), самовар, казан, горы фруктов и баурсаков.
Соседи и родня рассаживаются, аксакал занимает төр. Тень перил ложится на скатерть
орнаментом қошқар мүйіз. Смех, пар от чая.
**Титр:** «Богатство — это когда есть куда позвать людей».

**ПРОМТ — стилл:**
```
[STYLE] Wide terrace of [CHAR-HOUSE] at golden hour opening to the mountain
valley: long dastarkhan table with white cloth, samovar, kazan, piles of
fruit and golden baursaks; Kazakh neighbors and family taking seats, elder
aqsaqal at the head facing the door, children running; railing shadow
falling on the cloth like a subtle qoshqar-muiz ornament; snow peaks glowing
pink --ar 21:9 [NEG]
```
**ПРОМТ — видео:**
```
Glass door slides away, camera walks out onto the terrace into golden light,
slight rise and widening; people settle around the long table, steam from
the samovar, laughter, kids darting; mountains glow behind. 8 seconds.
```
**Инструкция:** Групповые сцены — самое слабое место генераторов (лица, руки, приборы):
генерировать общий план с людьми на СРЕДНЕЙ крупности (не ближе пояса), а «вкусные»
детали стола — отдельными ДТЛ-стиллами (самовар, баурсаки, руки над чашкой) для
перебивок автономной версии. Тень-орнамент на скатерти — добавить в композите, если
генератор не удержит (Photoshop/AE, режим multiply).

---

### ◼ КАДР 14 — «Дастархан» (кульминация тепла)
**Хронометраж:** 10 сек · **Скролл:** 1,5 экрана · **План:** СРД по кругу стола → КРП
**Действие:** Камера медленно плывёт вдоль дастархана: пиалы передаются из рук в руки,
аже (та самая, из аула — приехала!) разливает чай «с уважением» — на донышко; аксакал
поднимает руки — короткий бата (благословение), все проводят ладонями по лицу. АМИР-взрослый
встречается глазами с женой. Общий смех. И — камера находит в конце стола РЕБЁНКА
(дочь Амира, 6–7 лет), которая уже слезла со стула и устроилась в углу террасы с альбомом.
**Титр:** «Шаңырағың биік болсын. Пусть твой шанырак будет высоким».

**ПРОМТ — стилл:**
```
[STYLE] Slow travel along the dastarkhan at dusk: piala bowls passed hand to
hand, grandmother [CHAR-AZHE] pouring tea the respectful shallow way, elder
raising hands in bata blessing, faces lit warm by string lights, mountains
deep blue behind; at the far end a small girl slips away with a sketchbook
--ar 21:9 [NEG]
```
**ПРОМТ — видео:**
```
Slow lateral dolly along the feast table, hands passing bowls, tea steam,
warm laughter; the move ends finding a little girl leaving the table with a
sketchbook toward the terrace corner. 10 seconds, one move.
```
**Инструкция:** Бата (жест ладонями по лицу) генераторы могут не знать — снять руки
отдельным ДТЛ-клипом (или доснять живьём одну деталь — это допустимо и сильно поднимет
достоверность). Девочка-художница должна костюмом/светом отличаться от взрослых, чтобы
глаз сам её нашёл: белое платье — пятно «ақ» в тёплом кадре.

---

### ◼ КАДР 15 — «Ребёнок рисует юрту» (второй ключ = зеркало кадра 04)
**Хронометраж:** 10 сек · **Скролл:** 1,5 экрана · **План:** СРД → КРП → ДТЛ (зеркально кадру 04)
**Действие:** Угол террасы. Девочка лежит на животе (та же поза, что Амир в детстве —
зеркальная композиция!), рисует акварелью: **юрту** под синим небом, рядом — горы и
маленький дом. Стакан с мутной водой. Свет гирлянды. Камера наезжает через плечо —
рисунок заполняет кадр. Капля с кисточки падает — синее небо расплывается.
**Титр:** «Мечта не кончается. Она передаётся».

**ПРОМТ — стилл:**
```
[STYLE] Mirror composition of the earlier veranda scene: a Kazakh girl of 7
in a white dress lying on her stomach on the terrace floor under warm string
lights, painting a watercolor of a white yurt beneath a huge cerulean sky
with mountains and a small house beside it [WATERCOLOR], glass of clouded
water, tin paintbox; over-the-shoulder, painting fills lower third, dusk
--ar 21:9 [NEG]
```
**ПРОМТ — видео:**
```
Slow push-in over the girl's shoulder toward the watercolor yurt; brush adds
a stroke; a water drop falls and the cerulean sky blooms wet-on-wet; camera
closes until the painting fills 80% of frame. 10 seconds.
```
**Инструкция:** Композиция, оптика, движение — ПОКАДРОВО зеркалят кадр 04 (можно подложить
кадр 04 как структурный референс). Рисунок юрты — второй канонический акварельный ассет:
создать заранее, вкомпоновать. Юрта на рисунке — с правильным шанараком (крест кульдреуша
читается даже в наивных мазках — деталь, которую заметят свои).

---

### ◼ КАДР 16 — «Кольцо» (эпилог)
**Хронометраж:** 10 сек · **Скролл:** 1,5 экрана + финальная секция · **План:** ДТЛ → ДЛН
**Действие:** Камера входит в рисунок юрты (как в кадре 05) — мазки оживают — и акварель
проявляется… в кадр 01: та же долина, тот же хребет, та же река. Но свет — рассвет нового
дня, и в долине, рядом с аулом, теперь виден и новый дом с террасой. Дымок над юртой,
дымок над домом. Камера замирает. Тишина, одна нота домбры.
**Финальный титр:** «QAZAQ DREAM. Мечта, у которой есть адрес» → манифест (см. ТЗ).

**ПРОМТ — стилл:**
```
[STYLE] [WORLD] The dawn valley of the opening shot seen again: snow ridge,
silver river, the aul with smoke plumes — and now also the new modern house
[CHAR-HOUSE] with its terrace near the river, its round skylight catching
first light, thin smoke from both the yurt and the house; new day light,
subtle and hopeful --ar 21:9 [NEG]
```
**ПРОМТ — видео:**
```
Emerging from watercolor into the photoreal dawn valley (reverse of the
first transition), then a very slow drift backward and up, letting the
valley breathe; smoke rises from both yurt and new house; light warms.
10 seconds, ends on a long hold.
```
**Инструкция:** Генерировать из стилла кадра 01 через image-edit («add the modern house
near the river, dawn light») — ландшафт обязан совпасть с прологом, зритель должен
УЗНАТЬ кадр. Переход акварель→реальность — тот же приём, что кадр 05 (реюз пайплайна).
На сайте после остановки камеры скролл продолжает движение в текст манифеста и финальный
блок (см. ТЗ). Автономная версия: фейд в чёрный, логотип, тишина, последний удар домбры.

---

## 5. Сводная таблица производства

| # | Кадр | Клипов | Генерация стиллов | Генерация видео | Композитинг |
|---|---|---|---|---|---|
| 01 | Долина | 1×10с | MJ/FLUX, 4–6 дублей | Kling/Veo dolly-in | цветокор |
| 02 | Приближение | 1×10с | first/last frame | Kling F+L | стык с 01 |
| 03 | Жизнь аула | 3×5с | 3 стилла ×8–10 дублей | i2v по каждому | сборка триптиха |
| 04 | Ребёнок рисует | 1×10с | скан акварели + композит | i2v push-in | клякса → 05 |
| 05 | Сквозь рисунок | 1×8с | макро-акварель | морф или 2 клипа | диззолв/displace |
| 06 | Город | 1×10с | реф-фото Астаны | аэро-спуск + follow | — |
| 07 | Поиск | 1×10с | ассет рисунка (worn) | лат. тревеллинг | плашки-тезисы |
| 08 | Проявление | 1×10с | фон + акварель-дом | арк вокруг героя | слоёный композит |
| 09 | Чертёж | 1×8с | фон | статик | SVG line-draw в AE |
| 10 | Стройка | 4×3с | 4 фазы, 1 ракурс | морфы фаз F+L | склейка таймлапса |
| 11 | Порог | 1×8с | эскизы интерьера | POV steadicam | матч с 03c |
| 12 | Комнаты | 3×4-5с | 4 интерьерных стилла | passing в проёмах | швы в дверях |
| 13 | Терраса | 1×8с | общий + ДТЛ-пакет | выход в ширь | тень-орнамент |
| 14 | Дастархан | 1×10с | средняя крупность | лат. долли | ДТЛ-вставки |
| 15 | Девочка рисует | 1×10с | зеркало 04, скан юрты | i2v push-in | клякса → 16 |
| 16 | Кольцо | 1×10с | edit стилла 01 | реверс-морф | манифест |

**Итого:** ~21 клип, ~160 сек полезного материала, 30–40 канонических стиллов,
2 рукотворных акварельных ассета, 1 векторный чертёжный пакет.

## 6. Общие производственные правила

1. **Сначала стиллы, потом видео.** Ни один клип не генерируется без утверждённого
   стилл-кейфрейма. Стиллы дёшевы — видео дорого.
2. **Один стиль-сид.** `[STYLE]` + style-reference (MJ `--sref` от 3–5 лучших кадров
   первого батча) применяется ко ВСЕМ последующим генерациям.
3. **Бесшовность = first/last frame.** Каждый стык клипов задаётся ПАРОЙ кейфрейм-стиллов.
   Важно: не извлекать деградировавший последний кадр из готового видео (качество дрейфует
   по цепочке) — кейфрейм стыка генерируется заново как стилл (FLUX Kontext / Nano Banana:
   «та же сцена, камера ближе») и служит одновременно концом клипа N и началом клипа N+1.
   Вести таблицу «кадров-стыков», хранить их в PNG без сжатия.
4. **Канонические ассеты не перегенерируются:** два акварельных рисунка, эскизы дома,
   чертежи — это файлы, которые вкомпоновываются, а не «пересочиняются» генератором.
5. **Отбраковка:** руки, лица на дальних планах, текст на вывесках, геометрия окон.
   Правило: артефакт, который замечаешь со второго просмотра, зритель заметит с первого.
6. **Апскейл финалов** до 4K (Topaz/Magnific) — сайт кадрирует 2.39:1 под вьюпорты.
7. **Никаких «рендеров, выданных за фото»** в подписях (правило бренда AMIR PARAMOUNT):
   фильм подаётся как художественное высказывание, не как фотопортфолио.
