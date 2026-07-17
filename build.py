#!/usr/bin/env python3
"""
AMIR PARAMOUNT — генератор изометрических сцен.

Знак бренда — три слоистые плоскости в аксонометрии. Изометрический объём
состоит из тех же примитивов, поэтому каждая коробка показывает ровно три
грани, и они красятся в три цвета логотипа:

    верх   -> Sand        (замысел)
    левая  -> Sage Steel  (инженерия)
    правая -> Basalt      (построенное)

Так склад, кран, вагон и дорога собраны из блоков логотипа буквально.

Геометрия считается, а не рисуется от руки: изометрия требует точности.
Запуск:  python3 build.py   -> перезаписывает index.html
"""
import math, os

COS30 = math.cos(math.radians(30))
HERE = os.path.dirname(os.path.abspath(__file__))

# ----------------------------------------------------------------- проекция
def iso(x, y, z):
    """Мировые координаты -> экранные. x — вправо-вниз, y — влево-вниз, z — вверх."""
    return ((x - y) * COS30, (x + y) * 0.5 - z)

def P(points):
    return " ".join("%.1f,%.1f" % p for p in points)

# --------------------------------------------------------------- примитивы
class Scene:
    def __init__(self):
        self.items = []          # (глубина, svg)
        self.ox = 0.0            # смещение текущего участка мира
        self.oy = 0.0

    def add(self, depth, svg):
        self.items.append((depth, svg))

    def render(self, pad=14):
        # алгоритм художника: дальние объекты рисуются первыми
        body = "".join(s for _, s in sorted(self.items, key=lambda i: i[0]))
        return body

def line(a, b):
    return '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>' % (a[0], a[1], b[0], b[1])

def box(sc, x, y, z, w, d, h, cls="", i=None, floors=0, mull=0):
    """Коробка: три видимые грани = три плоскости логотипа.
       floors — этажные членения, mull — вертикальные мул­лионы на фасадах."""
    x += sc.ox; y += sc.oy
    top   = [iso(x, y, z+h), iso(x+w, y, z+h), iso(x+w, y+d, z+h), iso(x, y+d, z+h)]
    left  = [iso(x, y+d, z), iso(x+w, y+d, z), iso(x+w, y+d, z+h), iso(x, y+d, z+h)]
    right = [iso(x+w, y, z), iso(x+w, y+d, z), iso(x+w, y+d, z+h), iso(x+w, y, z+h)]
    det = []
    for k in range(1, floors):
        zz = z + h * k / float(floors)
        det.append(line(iso(x, y+d, zz), iso(x+w, y+d, zz)))
        det.append(line(iso(x+w, y, zz), iso(x+w, y+d, zz)))
    for k in range(1, mull):
        xx = x + w * k / float(mull)
        det.append(line(iso(xx, y+d, z), iso(xx, y+d, z+h)))
        yy = y + d * k / float(mull)
        det.append(line(iso(x+w, yy, z), iso(x+w, yy, z+h)))
    g = ('<g class="obj %s"%s>'
         '<polygon class="f-l" points="%s"/>'
         '<polygon class="f-r" points="%s"/>'
         '<polygon class="f-t" points="%s"/>'
         '%s</g>') % (cls, (' style="--i:%d"' % i) if i is not None else "",
                      P(left), P(right), P(top),
                      ('<g class="det">%s</g>' % "".join(det)) if det else "")
    sc.add(x + y + z * .01, g)
    return g

def tank(sc, x, y, r, h, i=None):
    """Резервуар: восьмигранная призма с обвязкой и лестницей."""
    x += sc.ox; y += sc.oy
    n = 8
    ring = lambda z: [iso(x + r + r*math.cos(2*math.pi*k/n), y + r + r*math.sin(2*math.pi*k/n), z)
                      for k in range(n)]
    bot, top = ring(0), ring(h)
    walls = []
    for k in range(n):
        j = (k + 1) % n
        # отсечение задних граней: зритель находится со стороны +x+y,
        # значит грань видна, когда её нормаль направлена туда же
        th = 2 * math.pi * (k + 0.5) / n
        nx, ny = math.cos(th), math.sin(th)
        if nx + ny <= 0:
            continue
        quad = [bot[k], bot[j], top[j], top[k]]
        cls = "f-r" if nx >= ny else "f-l"     # к правой грани ближе -> basalt
        walls.append('<polygon class="%s" points="%s"/>' % (cls, P(quad)))
    def visible(k):
        th = 2 * math.pi * (k + 0.5) / n
        return math.cos(th) + math.sin(th) > 0
    # обвязочный пояс рисуем только по видимым граням, иначе он «просвечивает»
    rings = ""
    for band_z in (h * .55, h * .82):
        band = ring(band_z)
        rings += "".join(line(band[k], band[(k+1) % n]) for k in range(n) if visible(k))
    g = ('<g class="obj"%s>%s<polygon class="f-t" points="%s"/>'
         '<g class="det">%s</g></g>') % (
        (' style="--i:%d"' % i) if i is not None else "", "".join(walls), P(top), rings)
    sc.add(x + y + 0.2, g)

def piperack(sc, x, y, length, z=0, h=9, i=None):
    """Эстакада труб — фирменный элемент промплощадки."""
    x += sc.ox; y += sc.oy
    parts, det = [], []
    k = 0
    while k <= length:
        parts.append(box_raw(x + k, y, z, 1.0, 1.0, h))
        parts.append(box_raw(x + k, y + 6, z, 1.0, 1.0, h))
        k += 9
    parts.append(box_raw(x, y, z + h, length, 1.0, 1.0))
    parts.append(box_raw(x, y + 6, z + h, length, 1.0, 1.0))
    for p in (1.6, 3.2, 4.8):
        det.append(line(iso(x, y + p, z + h + 1.6), iso(x + length, y + p, z + h + 1.6)))
    g = '<g class="obj"%s>%s<g class="pipe">%s</g></g>' % (
        (' style="--i:%d"' % i) if i is not None else "", "".join(parts), "".join(det))
    sc.add(x + y + 0.3, g)

def truck(sc, x, y, i=None):
    """Фура: тягач и полуприцеп."""
    x += sc.ox; y += sc.oy
    g = '<g class="obj"%s>%s%s</g>' % (
        (' style="--i:%d"' % i) if i is not None else "",
        box_raw(x, y, .4, 4.5, 2.6, 3.4), box_raw(x + 5, y, .4, 12, 2.6, 4.2))
    sc.add(x + y + 0.4, g)

def lightmast(sc, x, y, h=20, i=None):
    """Мачта освещения."""
    x += sc.ox; y += sc.oy
    g = '<g class="obj"%s>%s%s</g>' % (
        (' style="--i:%d"' % i) if i is not None else "",
        box_raw(x, y, 0, .8, .8, h), box_raw(x - 1.2, y - 1.2, h, 3.2, 3.2, .9))
    sc.add(x + y + 0.5, g)

def fence(sc, x, y, length, along_x=True, i=None):
    """Ограждение площадки — читается как периметр."""
    x += sc.ox; y += sc.oy
    det, k = [], 0
    while k <= length:
        a = iso(x + k, y, 0) if along_x else iso(x, y + k, 0)
        b = iso(x + k, y, 3.2) if along_x else iso(x, y + k, 3.2)
        det.append(line(a, b))
        k += 4
    top = line(iso(x, y, 3.0), iso(x + length, y, 3.0)) if along_x \
        else line(iso(x, y, 3.0), iso(x, y + length, 3.0))
    g = '<g class="obj"%s><g class="fence">%s%s</g></g>' % (
        (' style="--i:%d"' % i) if i is not None else "", "".join(det), top)
    sc.add(x + y - 300, g)

def gable(sc, x, y, z, w, d, rise, i=None):
    """Двускатная крыша: конёк вдоль оси x, поднят на rise над отметкой z."""
    x += sc.ox; y += sc.oy
    ym = y + d / 2.0
    r1, r2 = iso(x, ym, z + rise), iso(x + w, ym, z + rise)
    slope_l = [iso(x, y+d, z), iso(x+w, y+d, z), r2, r1]   # ближний скат
    slope_r = [iso(x, y, z), iso(x+w, y, z), r2, r1]       # дальний скат
    gab     = [iso(x+w, y, z), iso(x+w, y+d, z), r2]       # торец фронтона — стена
    # оба ската — кровля (sand / затенённый sage), basalt остаётся стене
    g = ('<g class="obj"%s>'
         '<polygon class="f-l" points="%s"/>'
         '<polygon class="f-r" points="%s"/>'
         '<polygon class="f-t" points="%s"/>'
         '</g>') % ((' style="--i:%d"' % i) if i is not None else "",
                    P(slope_r), P(gab), P(slope_l))
    sc.add(x + y + z * .01 + .5, g)

def sawtooth(sc, x, y, z, w, d, n, rise, i=None):
    """Пилообразная кровля — северный свет. Опора промышленной архитектуры."""
    x += sc.ox; y += sc.oy
    step = d / float(n)
    out = []
    for k in range(n):
        y0 = y + k * step
        glass = [iso(x, y0, z), iso(x+w, y0, z), iso(x+w, y0, z+rise), iso(x, y0, z+rise)]
        slope = [iso(x, y0, z+rise), iso(x+w, y0, z+rise), iso(x+w, y0+step, z), iso(x, y0+step, z)]
        side  = [iso(x+w, y0, z), iso(x+w, y0, z+rise), iso(x+w, y0+step, z)]
        out.append('<polygon class="f-l" points="%s"/>'
                   '<polygon class="f-r" points="%s"/>'
                   '<polygon class="f-t" points="%s"/>' % (P(glass), P(side), P(slope)))
    g = '<g class="obj"%s>%s</g>' % ((' style="--i:%d"' % i) if i is not None else "", "".join(out))
    sc.add(x + y + z * .01 + .5, g)

def grid(sc, x, y, w, d, step=10):
    """Разбивочная сетка площадки."""
    x += sc.ox; y += sc.oy
    ln = []
    k = 0
    while k <= w:
        a, b = iso(x+k, y, 0), iso(x+k, y+d, 0)
        ln.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>' % (a[0], a[1], b[0], b[1]))
        k += step
    k = 0
    while k <= d:
        a, b = iso(x, y+k, 0), iso(x+w, y+k, 0)
        ln.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>' % (a[0], a[1], b[0], b[1]))
        k += step
    sc.add(-9999, '<g class="grid">%s</g>' % "".join(ln))

def slab(sc, x, y, w, d, cls="f-t", op="", i=None):
    """Плита площадки. Обязательно в .obj — иначе останется висеть после
       разборки, когда все остальные объекты уже исчезли."""
    x += sc.ox; y += sc.oy
    q = [iso(x, y, 0), iso(x+w, y, 0), iso(x+w, y+d, 0), iso(x, y+d, 0)]
    sc.add(x + y - 500, '<g class="obj"%s><polygon class="%s" points="%s"%s/></g>' % (
        (' style="--i:%d"' % i) if i is not None else ' style="--i:0"', cls, P(q), op))

def road(sc, x, y, w, d, i=None):
    """Улица с осевой разметкой."""
    x += sc.ox; y += sc.oy
    q = [iso(x, y, .3), iso(x+w, y, .3), iso(x+w, y+d, .3), iso(x, y+d, .3)]
    marks = []
    k = 3
    ym = y + d / 2.0
    while k < w - 3:
        a, b = iso(x+k, ym, .4), iso(x+k+5, ym, .4)
        marks.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>' % (a[0], a[1], b[0], b[1]))
        k += 10
    g = ('<g class="obj road"%s><polygon class="f-road" points="%s"/>'
         '<g class="road-mark">%s</g></g>') % (
        (' style="--i:%d"' % i) if i is not None else "", P(q), "".join(marks))
    sc.add(x + y - 400, g)

def rail(sc, x, y, w, i=None):
    """Железнодорожная ветка: две нити и шпалы."""
    x += sc.ox; y += sc.oy
    sl = []
    k = 0
    while k <= w:
        a, b = iso(x+k, y, .4), iso(x+k, y+5, .4)
        sl.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>' % (a[0], a[1], b[0], b[1]))
        k += 3.2
    r1a, r1b = iso(x, y+1.2, .8), iso(x+w, y+1.2, .8)
    r2a, r2b = iso(x, y+3.8, .8), iso(x+w, y+3.8, .8)
    g = ('<g class="obj track"%s><g class="sleeper">%s</g>'
         '<line class="railline" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>'
         '<line class="railline" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/></g>') % (
        (' style="--i:%d"' % i) if i is not None else "", "".join(sl),
        r1a[0], r1a[1], r1b[0], r1b[1], r2a[0], r2a[1], r2b[0], r2b[1])
    sc.add(x + y - 380, g)

def crane(sc, x, y, h=54, jib=46, back=16, i=None):
    """Башенный кран: мачта, стрела, противовес, трос и груз."""
    x += sc.ox; y += sc.oy
    parts = []
    # мачта
    parts.append(box_raw(x, y, 0, 3.2, 3.2, h))
    # решётка мачты
    lat = []
    k = 4
    while k < h - 3:
        a, b = iso(x, y, k), iso(x+3.2, y, k+4)
        lat.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>' % (a[0], a[1], b[0], b[1]))
        k += 8
    parts.append('<g class="lattice">%s</g>' % "".join(lat))
    # кабина
    parts.append(box_raw(x-.6, y-.6, h, 4.4, 4.4, 3.4))
    # стрела и противовесная консоль
    parts.append(box_raw(x, y+.7, h+3.4, jib, 1.8, 1.8))
    parts.append(box_raw(x-back, y+.7, h+3.4, back, 1.8, 1.4))
    # противовес
    parts.append(box_raw(x-back-2.4, y, h+2.2, 3.2, 3.2, 3.6))
    # оголовок и расчалки
    apex = iso(x+1.6, y+1.6, h+13)
    t1 = iso(x+jib-2, y+1.6, h+5.2)
    t2 = iso(x-back+1, y+1.6, h+4.8)
    base = iso(x+1.6, y+1.6, h+3.4)
    parts.append('<g class="tie"><line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>'
                 '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>'
                 '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/></g>' % (
        apex[0], apex[1], t1[0], t1[1], apex[0], apex[1], t2[0], t2[1],
        apex[0], apex[1], base[0], base[1]))
    # трос и груз
    hook_x = x + jib * .62
    ha, hb = iso(hook_x, y+1.6, h+3.4), iso(hook_x, y+1.6, 9)
    parts.append('<g class="hoist"><line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/></g>' % (
        ha[0], ha[1], hb[0], hb[1]))
    parts.append(box_raw(hook_x-2.2, y-.6, 5, 4.4, 4.4, 4))
    g = '<g class="obj crane"%s>%s</g>' % ((' style="--i:%d"' % i) if i is not None else "", "".join(parts))
    # честная глубина: кран, стоящий за корпусом, должен им перекрываться
    sc.add(x + y + 0.6, g)

def box_raw(x, y, z, w, d, h):
    top   = [iso(x, y, z+h), iso(x+w, y, z+h), iso(x+w, y+d, z+h), iso(x, y+d, z+h)]
    left  = [iso(x, y+d, z), iso(x+w, y+d, z), iso(x+w, y+d, z+h), iso(x, y+d, z+h)]
    right = [iso(x+w, y, z), iso(x+w, y+d, z), iso(x+w, y+d, z+h), iso(x+w, y, z+h)]
    return ('<polygon class="f-l" points="%s"/><polygon class="f-r" points="%s"/>'
            '<polygon class="f-t" points="%s"/>') % (P(left), P(right), P(top))

def frame(sc, x, y, cols, rows, span=12, h=22, i=None):
    """Стальной каркас: колонны и ригели. Строится, а не стоит."""
    x += sc.ox; y += sc.oy
    parts = []
    for cx in range(cols):
        for cy in range(rows):
            parts.append(box_raw(x + cx*span, y + cy*span, 0, 1.4, 1.4, h))
    for cy in range(rows):
        parts.append(box_raw(x, y + cy*span, h, (cols-1)*span + 1.4, 1.4, 1.4))
    for cx in range(cols):
        parts.append(box_raw(x + cx*span, y, h, 1.4, (rows-1)*span + 1.4, 1.4))
    g = '<g class="obj"%s>%s</g>' % ((' style="--i:%d"' % i) if i is not None else "", "".join(parts))
    sc.add(x + y + 300, g)

def viewbox(scene_fn, pad=18):
    """Собирает сцену и вычисляет viewBox по фактическим точкам."""
    sc = Scene()
    scene_fn(sc)
    body = sc.render()
    import re
    nums = re.findall(r'(-?\d+\.?\d*),(-?\d+\.?\d*)', body)
    xs = [float(a) for a, _ in nums]; ys = [float(b) for _, b in nums]
    for tag in re.finditer(r'x1="(-?[\d.]+)" y1="(-?[\d.]+)" x2="(-?[\d.]+)" y2="(-?[\d.]+)"', body):
        xs += [float(tag.group(1)), float(tag.group(3))]
        ys += [float(tag.group(2)), float(tag.group(4))]
    x0, x1 = min(xs) - pad, max(xs) + pad
    y0, y1 = min(ys) - pad, max(ys) + pad
    return 'viewBox="%.1f %.1f %.1f %.1f"' % (x0, y0, x1 - x0, y1 - y0), body

# -------------------------------------------------------------------- мир
# Площадки стоят на ОДНОМ пятне и сменяют друг друга. Скролл не возит камеру
# по готовому миру, а строит объект: пустая площадка -> сборка -> разборка ->
# на том же месте встаёт следующий. Постоянна только сетка разбивки.

def place_plant(sc):
    """Завод: корпус с пилокровлей, резервуары, эстакада, подъездная улица."""
    road(sc, -16, 78, 132, 13, i=0)
    slab(sc, 6, 4, 62, 44, "f-slab")
    box(sc, 8, 6, 0, 58, 40, 16, i=1, mull=7)
    sawtooth(sc, 8, 6, 16, 58, 40, 5, 6, i=2)
    box(sc, 8, 47, 0, 14, 6, 9, i=3)
    tank(sc, 76, 6, 7, 22, i=4)
    tank(sc, 76, 24, 5.5, 17, i=5)
    piperack(sc, 8, 52, 58, h=8, i=6)
    for k in range(4):
        box(sc, 12 + k*13, 60, 0, 11, 5, 5, i=7+k)
    box(sc, 12, 60, 5, 11, 5, 5, i=11)
    truck(sc, 74, 62, i=12)
    lightmast(sc, 70, 46, 22, i=13)
    lightmast(sc, 2, 46, 22, i=14)
    crane(sc, 92, 46, h=54, jib=44, i=15)

def place_yard(sc):
    """Логистический узел: две ветки, вагоны, склад, штабели, фуры."""
    rail(sc, -16, 4, 132, i=0)
    rail(sc, -16, 16, 132, i=1)
    box(sc, 4, 34, 0, 92, 24, 14, i=2, mull=10)
    gable(sc, 4, 34, 14, 92, 24, 9, i=3)
    for k in range(4):
        box(sc, 6 + k*23, 4.4, .8, 19, 4.2, 5.2, i=4+k, mull=3)
    for k in range(3):
        box(sc, 14 + k*30, 16.4, .8, 24, 4.2, 2.2, i=8+k)
    for r_ in range(3):
        for k in range(4):
            box(sc, 12 + k*13, 66, r_*5, 11, 5, 5, i=11 + r_*4 + k)
    truck(sc, 76, 62, i=24)
    truck(sc, 94, 62, i=25)
    lightmast(sc, 104, 30, 20, i=26)
    crane(sc, 106, 58, h=48, jib=38, back=14, i=27)

def place_build(sc):
    """Стройка: каркас в сборке — конструктив виден насквозь."""
    road(sc, -16, 78, 132, 13, i=0)
    slab(sc, -2, -2, 76, 62, "f-slab")
    frame(sc, 4, 4, 5, 4, span=14, h=28, i=1)
    box(sc, 4, 4, 28, 58, 43, 1.4, i=2)
    box(sc, 4, 4, 14, 30, 43, 1.0, i=3)
    for k in range(4):
        box(sc, 6 + k*15, 66, 0, 12, 5, 2.4, i=4+k)
        box(sc, 6 + k*15, 66, 2.4, 12, 5, 2.4, i=8+k)
    piperack(sc, 76, 6, 34, h=7, i=12)
    lightmast(sc, 70, 60, 20, i=13)
    truck(sc, 74, 64, i=14)
    crane(sc, 88, 30, h=60, jib=42, i=15)

def place_city(sc):
    """Квартал: разноэтажная застройка, пром-корпус, улицы."""
    road(sc, -16, 40, 140, 12, i=0)
    road(sc, 46, -16, 12, 118, i=1)
    box(sc, 2, 2, 0, 34, 26, 30, i=2, floors=6, mull=5)
    box(sc, 2, 2, 30, 34, 26, 2, i=3)
    box(sc, 62, 2, 0, 22, 22, 46, i=4, floors=9, mull=4)
    box(sc, 62, 2, 46, 22, 22, 2, i=5)
    box(sc, 90, 6, 0, 18, 16, 24, i=6, floors=5, mull=3)
    box(sc, 2, 58, 0, 38, 28, 14, i=7, mull=6)
    sawtooth(sc, 2, 58, 14, 38, 28, 4, 5, i=8)
    box(sc, 62, 56, 0, 26, 20, 18, i=9, mull=4)
    gable(sc, 62, 56, 18, 26, 20, 7, i=10)
    box(sc, 96, 58, 0, 12, 12, 36, i=11, floors=7)
    tank(sc, 112, 8, 6, 18, i=12)
    truck(sc, 14, 42, i=13)
    lightmast(sc, 42, 92, 18, i=14)
    crane(sc, 34, 88, h=62, jib=42, i=15)
    crane(sc, 92, 32, h=50, jib=34, back=12, i=16)

# fill — какую долю кадра занимает площадка при наводке

def place_axes(sc):
    """Разбивка по осям: плита и сетка колонн — всё посчитано и видно."""
    slab(sc, 0, 0, 84, 62, "f-slab", i=0)
    n = 1
    for cx in range(5):
        for cy in range(4):
            box(sc, 8 + cx*17, 8 + cy*15, 0, 3, 3, 15, i=n); n += 1
    box(sc, 8, 8, 15, 71, 48, 1.2, i=n); n += 1      # смонтированный ригельный пояс
    lightmast(sc, 90, 10, 18, i=n); n += 1
    lightmast(sc, 90, 54, 18, i=n); n += 1
    truck(sc, 6, 68, i=n)

def place_stages(sc):
    """Четыре шага на одной площадке: фундамент -> каркас -> стены -> сдача."""
    slab(sc, 0, 0, 118, 32, "f-slab", i=0)
    box(sc, 6, 5, 0, 20, 22, 1.6, i=1)                       # 01 фундамент
    frame(sc, 34, 5, 3, 3, span=9, h=16, i=2)                # 02 каркас
    box(sc, 62, 5, 0, 20, 22, 16, i=3, mull=4)               # 03 стены
    box(sc, 92, 5, 0, 20, 22, 16, i=4, mull=4)               # 04 сдача
    gable(sc, 92, 5, 16, 20, 22, 6, i=5)
    lightmast(sc, 4, 36, 16, i=6)
    truck(sc, 30, 36, i=7)
    crane(sc, 116, 12, h=44, jib=30, back=12, i=8)

def place_mix(sc):
    """Три направления в одном кадре: производство, инфраструктура, жильё."""
    road(sc, -12, 52, 136, 12, i=0)
    box(sc, 4, 4, 0, 30, 24, 12, i=1, mull=5)                # производство
    sawtooth(sc, 4, 4, 12, 30, 24, 3, 5, i=2)
    piperack(sc, 44, 4, 32, h=9, i=3)                        # инфраструктура
    tank(sc, 44, 24, 5, 14, i=4)
    box(sc, 88, 4, 0, 18, 18, 28, i=5, floors=6, mull=3)     # жильё
    box(sc, 88, 4, 28, 18, 18, 2, i=6)
    box(sc, 88, 26, 0, 18, 14, 16, i=7, floors=4, mull=3)
    lightmast(sc, 40, 46, 16, i=8)
    crane(sc, 112, 22, h=46, jib=32, i=9)

def place_hq(sc):
    """Офис компании: административный корпус со стилобатом."""
    road(sc, -12, 48, 124, 12, i=0)
    slab(sc, 0, 0, 62, 42, "f-slab", i=1)
    box(sc, 8, 6, 0, 30, 26, 34, i=2, floors=8, mull=5)
    box(sc, 8, 6, 34, 30, 26, 2, i=3)
    box(sc, 42, 10, 0, 14, 18, 12, i=4, mull=3)
    lightmast(sc, 4, 44, 16, i=5)
    truck(sc, 22, 44, i=6)
    truck(sc, 44, 44, i=7)

# fill — доля кадра под площадку. Оставляем место: при боковой подписи камера
# уводит объект в противоположную сторону, и объект не должен лезть под текст.
# Своя площадка на каждый скролл — ни одного повтора.
SITES = [
    ("plant",  place_plant,  0.60),   # Кто мы
    ("yard",   place_yard,   0.60),   # Надёжность
    ("build",  place_build,  0.58),   # Инженерия
    ("axes",   place_axes,   0.58),   # Прозрачность
    ("stages", place_stages, 0.62),   # Как работаем
    ("mix",    place_mix,    0.62),   # Направления
    ("hq",     place_hq,     0.56),   # Контакты
    # place_city больше не используется: раздел «Объекты» снят с сайта
]

def _bbox(body):
    """Габарит куска в экранных координатах — по фактическим точкам."""
    import re
    xs, ys = [], []
    for a, b in re.findall(r'(-?\d+\.?\d*),(-?\d+\.?\d*)', body):
        xs.append(float(a)); ys.append(float(b))
    for m in re.finditer(r'x1="(-?[\d.]+)" y1="(-?[\d.]+)" x2="(-?[\d.]+)" y2="(-?[\d.]+)"', body):
        xs += [float(m.group(1)), float(m.group(3))]
        ys += [float(m.group(2)), float(m.group(4))]
    return min(xs), min(ys), max(xs), max(ys)

FRAME_W, FRAME_H = 1600.0, 900.0

def _fit(b, fill):
    """Точка наводки и крупность: считаем из габарита, а не подбираем на глаз."""
    w, h = max(b[2]-b[0], 1e-6), max(b[3]-b[1], 1e-6)
    return {"x": (b[0]+b[2])/2.0, "y": (b[1]+b[3])/2.0,
            "s": min(FRAME_W*fill/w, FRAME_H*fill/h)}

def world_svg():
    """Сетка постоянна. Каждая площадка — свой слой, который собирается и разбирается."""
    g = Scene()
    grid(g, -22, -22, 156, 128, 10)
    layers = ['<g class="plot">%s</g>' % g.render()]
    for name, fn, _fill in SITES:
        s = Scene(); fn(s)
        layers.append('<g class="site" data-site="%s">%s</g>' % (name, s.render()))
    return ('<svg class="world__svg" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice" '
            'role="img" aria-label="Изометрическая площадка. По мере прокрутки на ней '
            'собираются и сменяют друг друга объекты: завод с пилообразной кровлей и '
            'резервуарами, логистический узел с железнодорожными ветками и складом, '
            'стальной каркас на стройке, жилой квартал с башенными кранами.">'
            '<g class="cam">%s</g></svg>' % "".join(layers))

def waypoints():
    """Наводка на каждую площадку + общий план пустой размеченной площадки."""
    out = []
    for name, fn, fill in SITES:
        s = Scene(); fn(s)
        w = _fit(_bbox(s.render()), fill)
        out.append('{"n":"%s","x":%.1f,"y":%.1f,"s":%.3f}' % (name, w["x"], w["y"], w["s"]))
    g = Scene(); grid(g, -22, -22, 156, 128, 10)
    w = _fit(_bbox(g.render()), 0.90)
    out.append('{"n":"plot","x":%.1f,"y":%.1f,"s":%.3f}' % (w["x"], w["y"], w["s"]))
    return "[" + ",".join(out) + "]"

if __name__ == "__main__":
    import sys
    sys.path.insert(0, HERE)
    from template import PAGE
    html = PAGE.replace("{{world}}", world_svg()).replace("{{waypoints}}", waypoints())
    with open(os.path.join(HERE, "index.html"), "w", encoding="utf-8") as f:
        f.write(html)
    print("index.html собран. Площадок: %d, объём: %d КБ" % (len(SITES), len(html)//1024))
    print("точки:", waypoints())
