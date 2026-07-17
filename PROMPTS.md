# Промты для генерации изображений — AMIR PARAMOUNT

Для блоков раздела **07 · Объекты**. Формат окна на сайте — **4:3**, срез плоскости
знака накладывается автоматически, поэтому в кадре нужен запас по краям.

> ⚠️ **Правило бренда.** Сгенерированное изображение — **атмосфера, а не портфолио**.
> Подписывать его как «наш объект» нельзя: бренд-бук прямо запрещает «рендеры,
> выданные за фото», а позиционирование построено на доверии. Как только появятся
> снимки реальных объектов — меняем на них.

---

## Базовый стиль (добавлять к каждому промту)

```
Style: restrained architectural photography, quiet premium, documentary — not advertising.
Muted desaturated palette strictly limited to: deep charcoal-green #2A2E2C, sage steel
#7F8B85, warm sand #D8CBB8, off-white concrete #F2EEE7. Soft overcast daylight, no harsh
sun, no golden hour, no HDR, no lens flare. Calm geometric composition with generous
negative space, strong horizontal and diagonal lines, precise structure. Fine grain,
natural contrast, subtle film-like tonality. Shot on medium format, 35–50mm equivalent,
deep focus. 4:3 aspect ratio, high resolution.

Avoid: saturated colors, blue sky, sunset, HDR, stock-photo people posing, handshakes,
workers giving thumbs up, hard hats with tablets, lens flare, drone-cliché symmetry,
3D-render look, plastic textures, watermarks, text, logos.
```

---

## Блок 01 — Промышленный объект

```
Industrial building exterior in Kazakhstan steppe. Long production hall with sawtooth
north-light roof, ribbed metal facade, concrete plinth. Steel pipe rack running along
the facade. Flat empty terrain, low horizon. Overcast diffuse light.
+ [БАЗОВЫЙ СТИЛЬ]
```

## Блок 02 — Инженерия / конструктив

```
Close architectural detail of a steel structural frame under construction. Bolted beam-
to-column connection, end plate, precise welds, clean geometry against a plain overcast
sky. Raw steel and concrete only. No people. Shallow depth on the joint, structure
receding behind.
+ [БАЗОВЫЙ СТИЛЬ]
```

## Блок 03 — Жильё бизнес-класса

```
Modern business-class residential building exterior, Astana. Restrained facade of
concrete, warm sand-toned panels and dark window reveals, strong horizontal floor lines.
Fragment of the building, not the whole block. Overcast soft daylight, no people, no cars.
+ [БАЗОВЫЙ СТИЛЬ]
```

---

## Дополнительно — фон и атмосфера (если понадобится)

```
Wide empty construction site at dawn, overcast. Surveyed ground, marking stakes and
string lines on bare earth, a single tower crane far in the background. Nothing built
yet. Cold muted palette, vast negative space, horizon line low.
+ [БАЗОВЫЙ СТИЛЬ]
```

---

## Как встроить

1. Сохранить как `work-01.jpg`, `work-02.jpg`, `work-03.jpg` в `06_website/assets/`.
2. В `template.py` в каждом блоке заменить

   ```html
   <div class="work__img"><span class="work__empty">Фото объекта</span></div>
   ```

   на

   ```html
   <div class="work__img"><img src="assets/work-01.jpg" alt="Описание объекта" loading="lazy"></div>
   ```

3. Заполнить подпись: название, назначение, площадь, год сдачи.
4. Пересобрать: `python3 build.py`

Обрезка по форме плоскости и `object-fit: cover` уже настроены — изображение сядет само.
