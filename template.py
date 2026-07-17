# -*- coding: utf-8 -*-
"""Шаблон страницы.

{{world}}     — площадки (генерируются build.py), каждая своя, без повторов
{{waypoints}} — точки наводки камеры

Страница зафиксирована. На старте пятно пустое: только разбивочная сетка.
Скролл собирает объект, потом разбирает его и строит на том же месте
следующий. Прокрутку не перехватываем — ход даёт пустой высокий блок.
"""

PAGE = r"""<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>AMIR PARAMOUNT — Промышленное и жилое строительство в Казахстане</title>
<meta name="description" content="Строим промышленные комплексы, инфраструктуру и жильё бизнес-класса в Казахстане. Срок, качество и прозрачность — под договором. Астана, +7 702 786 03 28.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@200;300;400;500&family=Jost:wght@200;300;400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/styles.css">
</head>
<body data-act="1">

<nav class="nav">
  <span class="nav__logos">
    <img class="nav__logo nav__logo--l" src="assets/symbol-light.png" alt="AMIR PARAMOUNT">
    <img class="nav__logo nav__logo--d" src="assets/symbol-dark.png" alt="" aria-hidden="true">
  </span>
  <span class="nav__act">01 · Замысел</span>
</nav>

<div class="stage">
  <div class="world">{{world}}</div>

  <div class="caps">

    <article class="cap cap--center" data-cap-act="1" data-cap-site="">
      <img class="cap__logo" src="assets/lockup-light.png" alt="AMIR PARAMOUNT">
      <h1>Строим объекты, которым доверяют до начала эксплуатации</h1>
      <p class="cap__sub">Промышленные комплексы, инфраструктура и жильё бизнес-класса. Астана, Казахстан</p>
    </article>

    <article class="cap cap--right" data-cap-act="1" data-cap-site="plant">
      <span class="lbl">01 · Кто мы</span>
      <h2>Инженерная надёжность высшего порядка</h2>
      <p>Берём объект целиком: от расчёта и проекта до передачи ключей. Промышленные комплексы, инженерные сети, жильё бизнес-класса.</p>
      <p>Международные стандарты и локальная ответственность: решения принимаются здесь, а не в головном офисе за тысячи километров.</p>
    </article>

    <article class="cap cap--left" data-cap-act="1" data-cap-site="yard">
      <span class="lbl">02 · Надёжность</span>
      <h2>Срок — не прогноз, а обязательство</h2>
      <p>Каждый третий объект в Астане сдаётся с нарушением сроков. До 40% застройщиков — под угрозой банкротства. Дата сдачи перестала что-либо значить.</p>
      <p>Мы возвращаем ей вес. Срок называется после расчёта, а риски — до подписания договора.</p>
    </article>

    <article class="cap cap--right" data-cap-act="2" data-cap-site="build">
      <span class="lbl">03 · Инженерия</span>
      <h2>Считаем до того, как строим</h2>
      <p>BIM-модель, расчёт конструкций, смета, авторский и технический надзор. Каждый узел посчитан и задокументирован — от фундамента до последнего болта.</p>
      <p>Инженерия — не этап работ. Это то, что держит объект следующие пятьдесят лет.</p>
    </article>

    <article class="cap cap--left" data-cap-act="2" data-cap-site="axes">
      <span class="lbl">04 · Прозрачность</span>
      <h2>Заказчик видит стройку, а не отчёт о стройке</h2>
      <p>Государственную приёмочную комиссию по многоквартирным домам упразднили в 2016 году. Контроль качества стал непрозрачным — и рынок этим воспользовался.</p>
      <p>Мы идём против течения: онлайн-мониторинг площадки, собственная приёмка по чек-листам, открытая исполнительная документация.</p>
    </article>

    <article class="cap cap--right" data-cap-act="2" data-cap-site="stages">
      <span class="lbl">05 · Как работаем</span>
      <h2>Четыре шага</h2>
      <div class="steps">
        <div class="step"><span class="step__n">01</span><div class="step__b"><h3>Проект</h3><p>BIM-модель, расчёт, смета. Риски названы до старта.</p></div></div>
        <div class="step"><span class="step__n">02</span><div class="step__b"><h3>Стройка</h3><p>Онлайн-мониторинг площадки в реальном времени.</p></div></div>
        <div class="step"><span class="step__n">03</span><div class="step__b"><h3>Контроль</h3><p>Собственная приёмка по чек-листам на каждом этапе.</p></div></div>
        <div class="step"><span class="step__n">04</span><div class="step__b"><h3>Сдача</h3><p>Передача в срок с гарантией и открытой документацией.</p></div></div>
      </div>
    </article>

    <article class="cap cap--left" data-cap-act="3" data-cap-site="mix">
      <span class="lbl">06 · Направления</span>
      <h2>Что мы строим</h2>
      <div class="dirs">
        <div class="dir"><h3>Промышленное строительство</h3><p>Заводы и производственные комплексы, объекты в СЭЗ и индустриальных парках. Проект, поставка, монтаж, пусконаладка.</p></div>
        <div class="dir"><h3>Инфраструктура</h3><p>Инженерные сети, транспортные и линейные объекты, обвязка промышленных площадок.</p></div>
        <div class="dir"><h3>Жильё бизнес-класса</h3><p>Премиальные комплексы для покупателя, которому доверие важнее цены.</p></div>
      </div>
    </article>

    <article class="cap cap--right" data-cap-act="3" data-cap-site="hq">
      <span class="lbl">07 · Контакты</span>
      <h2>Обсудим объект</h2>
      <p class="cap__sub" style="margin:0 0 1.4rem">Расскажите о задаче — ответим сроком, расчётом и составом работ, а не обещаниями.</p>
      <address class="contacts">
        <a href="https://go.2gis.com/" target="_blank" rel="noopener">
          <span class="contacts__k">Адрес</span>
          Республика Казахстан, г. Астана,<br>ул. Ж. Тархана, д. 4, оф. 210
        </a>
        <a href="tel:+77027860328">
          <span class="contacts__k">Телефон</span>+7 702 786 03 28
        </a>
        <a href="mailto:tooamirparamount@gmail.com">
          <span class="contacts__k">Почта</span>tooamirparamount@gmail.com
        </a>
      </address>
    </article>

  </div>

  <div class="rail" aria-hidden="true"><span class="rail__fill"></span></div>
  <span class="hint" aria-hidden="true">Листайте</span>

  <!-- Подпись студии: показывается только на последнем экране (класс at-end
       вешает скрипт). Знак в двух версиях — на светлых актах чёрный, на
       basalt белый: одной версией не обойтись. -->
  <a class="credit" href="https://devcore.kz" target="_blank" rel="noopener noreferrer">
    <span class="credit__by">Design by</span>
    <span class="credit__logos">
      <img class="credit__logo credit__logo--ink"   src="assets/devcore-black.svg" alt="DevCore, LLC">
      <img class="credit__logo credit__logo--paper" src="assets/devcore-white.svg" alt="" aria-hidden="true">
    </span>
  </a>
</div>

<!-- Ход прокрутки. Пустой: страница стоит, собираются только объекты. -->
<div class="scroll" aria-hidden="true"></div>

<script>window.AP_WAYPOINTS = {{waypoints}};</script>
<script src="assets/script.js"></script>
</body>
</html>
"""
