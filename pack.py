#!/usr/bin/env python3
"""
Готовит пакет для заливки на хостинг.

Кладёт в dist/ только то, что должно быть публичным, и собирает zip.
Исходники (build.py, template.py, PROMPTS.md) на сервер не попадают: они
лежали бы в открытом доступе по прямой ссылке.

Запуск:  python3 pack.py
Итог:    dist/  и  amir-paramount-site.zip
"""
import os, shutil, zipfile, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(HERE, "dist")
ZIP  = os.path.join(HERE, "amir-paramount-site.zip")

# Что уезжает на хостинг.
# CNAME нужен GitHub Pages, чтобы принять свой домен; если файла нет — пропускаем.
# .htaccess работает только на Apache (ps.kz); на Pages он просто лежит без дела.
INCLUDE_FILES = ["index.html", ".htaccess", "CNAME"]


def used_assets():
    """Только те ассеты, на которые реально есть ссылки.

    Список руками вести нельзя: забудешь вычеркнуть — и на хостинг уедет
    мёртвый файл (так уже случилось с lockup-dark.png на 120 КБ, это была
    четверть пакета).
    """
    import re
    text = ""
    for f in ["index.html", "assets/styles.css", "assets/script.js"]:
        p = os.path.join(HERE, f)
        if os.path.exists(p):
            text += open(p, encoding="utf-8").read()
    refs = set(re.findall(r'assets/([A-Za-z0-9._-]+)', text))

    have = set(os.listdir(os.path.join(HERE, "assets")))
    used = sorted(refs & have)
    dead = sorted(have - refs - {".DS_Store"})
    missing = sorted(refs - have)
    return used, dead, missing


def main():
    # 1) пересобираем index.html — чтобы не залить вчерашнюю версию
    print("Собираю index.html...")
    r = subprocess.run([sys.executable, "build.py"], cwd=HERE,
                       capture_output=True, text=True)
    if r.returncode != 0:
        print("Сборка упала:\n" + r.stderr)
        sys.exit(1)
    print("  " + r.stdout.strip().splitlines()[0])

    # 2) чистим и наполняем dist/
    if os.path.exists(DIST):
        shutil.rmtree(DIST)
    os.makedirs(DIST)

    for f in INCLUDE_FILES:
        src = os.path.join(HERE, f)
        if not os.path.exists(src):
            print("  ! нет файла: " + f)
            continue
        shutil.copy2(src, os.path.join(DIST, f))

    used, dead, missing = used_assets()
    if missing:
        print("  ! в разметке есть ссылки на отсутствующие файлы: " + ", ".join(missing))
        sys.exit(1)

    src = os.path.join(HERE, "assets")
    dst = os.path.join(DIST, "assets")
    os.makedirs(dst, exist_ok=True)
    for name in used:
        shutil.copy2(os.path.join(src, name), os.path.join(dst, name))

    if dead:
        saved = sum(os.path.getsize(os.path.join(src, n)) for n in dead) / 1024
        print("  не кладу в пакет (нет ссылок): %s — экономия %.0f КБ"
              % (", ".join(dead), saved))

    # 3) zip для загрузки через файловый менеджер панели
    if os.path.exists(ZIP):
        os.remove(ZIP)
    with zipfile.ZipFile(ZIP, "w", zipfile.ZIP_DEFLATED) as z:
        for root, _dirs, files in os.walk(DIST):
            for name in files:
                p = os.path.join(root, name)
                z.write(p, os.path.relpath(p, DIST))

    # 4) отчёт
    total = 0
    print("\nВ пакете:")
    for root, _dirs, files in os.walk(DIST):
        for name in sorted(files):
            p = os.path.join(root, name)
            size = os.path.getsize(p)
            total += size
            print("  %-34s %6.1f КБ" % (os.path.relpath(p, DIST), size / 1024))
    print("  %-34s %6.1f КБ" % ("ИТОГО", total / 1024))
    print("\nZIP: %s (%.1f КБ)" % (os.path.basename(ZIP), os.path.getsize(ZIP) / 1024))
    print("Заливать содержимое dist/ в корень сайта на хостинге.")


if __name__ == "__main__":
    main()
