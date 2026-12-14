<p align="center"><a href="assets/night-shift/fold.gif"><img src="assets/night-shift/bench-glass.jpg" width="33%" alt="Слева: бумажный кристалл под лампой — анимация сгиба"></a><a href="assets/night-shift/weeks-tape.svg"><img src="assets/night-shift/bench-tape.jpg" width="33%" alt="В центре: латунный считыватель — лист перфоленты"></a><a href="assets/night-shift/moth-projector.svg"><img src="assets/night-shift/bench-film.jpg" width="33%" alt="Справа: кинопроектор — мотылёк за решёткой"></a></p>

<p align="center">
  <em>Три кадра — <a href="assets/night-shift/bench-master.jpg">одна панорама</a>.</em><br>
  <picture><img src="assets/moth-rule.svg" width="616" alt=""></picture>
</p>

<!-- resize-scan:start -->
## Ширина окна вместо ручки сканера

**На компьютере медленно сузь и расширь окно браузера.** Картинка ниже будет менять не только размер, но и **срез синтетической детали** — прямо здесь, без JS, перезагрузки и открытия другого сайта.

<picture>
  <source media="(max-width: 599px)" srcset="assets/resize-scan/slice-00.svg">
  <source media="(max-width: 679px)" srcset="assets/resize-scan/slice-01.svg">
  <source media="(max-width: 759px)" srcset="assets/resize-scan/slice-02.svg">
  <source media="(max-width: 839px)" srcset="assets/resize-scan/slice-03.svg">
  <source media="(max-width: 919px)" srcset="assets/resize-scan/slice-04.svg">
  <source media="(max-width: 999px)" srcset="assets/resize-scan/slice-05.svg">
  <source media="(max-width: 1079px)" srcset="assets/resize-scan/slice-06.svg">
  <source media="(max-width: 1159px)" srcset="assets/resize-scan/slice-07.svg">
  <source media="(max-width: 1239px)" srcset="assets/resize-scan/slice-08.svg">
  <source media="(max-width: 1319px)" srcset="assets/resize-scan/slice-09.svg">
  <source media="(max-width: 1399px)" srcset="assets/resize-scan/slice-10.svg">
  <source media="(max-width: 1479px)" srcset="assets/resize-scan/slice-11.svg">
  <img src="assets/resize-scan/slice-12.svg" width="840" alt="Синтетическое сечение цилиндра с движущимся по глубине отверстием. Ширина окна выбирает один из 13 кадров; все кадры доступны отдельно в инструкции.">
</picture>

Это **13 заранее вычисленных кадров**, а не настоящий range-ползунок, медицинский сканер или расчёт на лету. Выбор делает браузер через `picture` → `source media`; ширина — всего окна в CSS-пикселях, не самой картинки. До 599 px показывается первый кадр, от 1480 px — последний, между ними шаг 80 px. Изменения происходят только при пересечении порогов.

На телефоне и маленьком экране все положения могут быть недоступны. **[Все кадры и таблица порогов без изменения окна](atlas/resize-scan.md)** · [Исходник для переноса TXT](assets/resize-scan/picture.txt). Это необычное применение уже знакомого responsive `picture`, не новая скрытая функция GitHub. Самопроизвольной анимации, звука и backend нет; все прежние разделы ниже сохранены.

<!-- resize-scan:end -->

<!-- dual-solid:start -->
## Поверни фигуру: AI с одной стороны, 3D с другой

**[Открыть настоящую вращаемую 3D-амбиграмму](atlas/dual-solid/README.md)**. Это одна геометрия, а не две картинки: с одного направления её силуэт читается как **AI**, после поворота примерно на четверть оборота — как **3D**.

Используется уже знакомый нативный STL-viewer GitHub; **новое здесь — сама двухликая конструкция, не ещё один движок**. Внутри нет текстур, анимации, JavaScript и сервера. Скачивание приложения не требуется. [STL-файл](assets/dual-solid/ai-3d.stl) · [Две точные проекции](assets/dual-solid/projections.svg) · [Как это вычислено и проверено](atlas/dual-solid.md).

Крутить нужно вручную; читаемость точных проекций не гарантирует такой же результат с любого перспективного ракурса. Это экранная скульптура, **не готовая модель для 3D-печати**. Все прежние разделы ниже сохранены.

<!-- dual-solid:end -->

<!-- fragment-quest:start -->
## Квест в одном Markdown: ссылки открывают скрытые сцены

**[Играть: «Сигнал потерян»](atlas/fragment-quest/README.md)** — семь сцен, два исхода, без JavaScript и бота. Выбери действие в открытой сцене: обычная ссылка меняет фрагмент адреса и в проверенном браузере раскрывает нужный закрытый `details`; прежнюю сцену закрывает общий `name`.

В отличие от конструктора из отдельных файлов, весь маршрут находится **в одном документе**. Это не инвентарь и не тайный сервер: все сцены можно раскрыть вручную. [Механизм и границы проверки](atlas/fragment-quest.md) · [Граф маршрутов JSON](assets/fragment-quest/graph.json).

Проверено на HTML из GitHub Markdown API в локальном Chromium; интерфейс github.com со своими скриптами может влиять на переходы. Поэтому у каждого действия указан номер сцены и есть ручной запасной путь. Корневой README здесь содержит вход, сама игра открывается отдельным Markdown-документом — не выдаём ссылку за встроенный игровой виджет.

<!-- fragment-quest:end -->

<!-- exclusive-panel:start -->
## Один экран — три режима, без JavaScript

**Нажми «02 · Движение» — «01 · Статика» закроется автоматически.** Затем открой исходник. Это настоящий переключаемый аккордеон **на этой же странице**, не переход в другой Markdown-файл и не скриншот интерфейса.

<details name="gitedit-motion-desk-v1" open>
<summary><strong>01 · Статика — рассмотреть кадр</strong></summary>

<img src="assets/motion-formats/poster.png" width="384" alt="Неподвижный бирюзовый куб и оранжевая точка со следом на прозрачном фоне.">

**Кадр без автодвижения.** Теперь открой второй режим: этот должен закрыться сам, а страница останется той же.

</details>
<details name="gitedit-motion-desk-v1">
<summary><strong>02 · Движение — открыть петлю</strong></summary>

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/motion-formats/poster.png">
  <img src="assets/motion-formats/cube.gif" width="384" alt="Записанная петля вращения куба, 32 кадра; это не управляемая 3D-модель.">
</picture>

**Тот же сюжет в движении.** При системном предпочтении уменьшенного движения показывается неподвижный кадр. Чтобы убрать петлю с экрана, открой другой режим или сверни этот. Это не точная пауза/перемотка GIF; декодирование и загрузка закрытого содержимого зависят от браузера.

</details>
<details name="gitedit-motion-desk-v1">
<summary><strong>03 · Исходник — повторить аккордеон</strong></summary>

Одинаковый **`name`** объединяет секции. Открытие одной закрывает другую. `open` задаёт только начальное раскрытие. Можно закрыть и последнюю — это аккордеон, не radio-tabs с обязательным выбранным пунктом.

```html
<details name="my-project-demo" open>
  <summary>Первый режим</summary>
  <p>Начальный экран.</p>
</details>
<details name="my-project-demo">
  <summary>Второй режим</summary>
  <p>Первый закроется при открытии второго.</p>
</details>
```

Для второй независимой группы выбери другое имя. Все секции с тем же именем в одном документе связаны, даже если стоят далеко друг от друга. Пустые строки после `summary` и перед закрытием `details` нужны, если внутри используется Markdown.

</details>

Управление: нажми заголовок мышью либо перейди к нему клавишей **Tab** и нажми **Enter / Пробел**. Без отправки данных, сохранения в Git и запуска Actions. Картинки взяты из уже существующей демонстрации форматов — новая возможность здесь именно взаимоисключающее раскрытие `details name`.

В старом браузере секции могут раскрываться независимо; содержимое останется доступным. Поддержка GitHub-санитайзера и браузера важна: [что проверено](atlas/exclusive-panel.md) · [готовый фрагмент TXT](assets/exclusive-panel/panel.txt). Для переноса картинок нужны также два локальных файла, перечисленные в инструкции. Это аккордеон, не настоящий видеоплеер и не скрытая возможность запускать JS.

<!-- exclusive-panel:end -->

<!-- sanitizer:start -->
## Обходы санитария: что разметка реально держит

**Каждый приём ниже проверен ответом GitHub Markdown API (режим `gfm`) 14 декабря 2026 года** — тем же способом, которым в атласе проверялись [квест](atlas/fragment-quest.md) и [просмотрщики](atlas/native.md). Санитайзер github.com вырезает `style`, `class` и обработчики событий, но у него есть список разрешённых атрибутов, и в него попадают старые презентационные атрибуты HTML. Здесь — только то, что прошло проверку: цвет, подсветка, свои якоря, врезка с обтеканием, таблица-раскладка и честный список мифов. [Протокол прогонов и источники](atlas/sanitizer.md).

### Цвет и «фон под словом» — через математику

Цветной текст там, где `<span style="color:...">` санитайзер молча обесцвечивает:

$\color{#EF6747}{\text{коралл «Ризографа»}}$ · $\color{#61419A}{\text{фиолет «Чертежа»}}$ · $\color{#18654E}{\text{зелень «Созвездия»}}$

Фон под отдельным словом — команда `\colorbox`, тоже не картинка:

$\colorbox{#FFF1D9}{{\color{#292948}{кремовая проба}}}$ и $\colorbox{#102622}{{\color{#ADF2CB}{тёмная проба}}}$

Краски — из картотеки красок этого README, значения совпадают с таблицей в разделе «Проявочная». Границы честно: буквы набраны математическим начертанием, поэтому шрифт отличается от основного текста; ссылки и **жирный внутри формулы не работают**; в мобильном приложении GitHub математика может не показываться.

**Формулы рисует клиентский скрипт.** Почти весь README рисуется на сервере, а формула — исключение: в ответе API она ещё не нарисована, там стоит заглушка `<math-renderer class="js-inline-math">`, и дорисовывает её JavaScript github.com уже в браузере. Теги `<script>`, `<iframe>` и `<style>` санитайзер, наоборот, не удаляет, а экранирует в видимый текст: читатель видит код, а не исполнение.

**За край колонки.** Формула — одна неразрывная строка: она не переносится по словам, как обычный текст. Ниже намеренно длинная строка — хвост может уйти за край колонки; что именно сделает GitHub с хвостом, обрезкой или прокруткой, покажет только ваш экран. Проверьте на компьютере и на телефоне:

$$\frac{4}{\pi}\left(\sin x+\frac{1}{3}\sin 3x+\frac{1}{5}\sin 5x+\cdots+\frac{1}{2k-1}\sin(2k-1)x\right)=\operatorname{sign}(x),\quad x\in(-\pi,\pi)$$

Это разложение знака в ряд Фурье, не декоративная строка: [тот же приём в картинке](assets/algorithmarium/fourier.svg) уже есть в Алgorithмарии.

### Подсветка и набор — без CSS

`<mark>` даёт <mark>жёлтую подсветку</mark> в обеих темах, `<ins>` — <ins>подчёркивание</ins>, `<strike>` — <strike>зачёркивание</strike>, `<samp>` — <samp>вывод программы</samp>, `<var>` — <var>переменную</var>, а `<ruby>` ставит подпись над словом: <ruby>Чтение<rt>читать</rt></ruby>. Синтаксис `==так==` остаётся на странице как текст с двойным знаком — миф.

### Свой якорь в любом месте, не только на заголовке

<a id="gitedit-sanitizer-demo"></a>

**Эта строка начинается с невидимой метки.** [Прыгнуть к ней](#gitedit-sanitizer-demo) — ссылка ведёт сюда, а не на заголовок: свой `<a id>` ставится перед любым абзацем. GitHub переписывает `id` в `user-content-…`, но ссылку оставляет голой, поэтому переход работает. Синтаксис `{#метка}` после заголовка GitHub не понимает — тоже миф. Метка переживёт переименование раздела; ссылка на заголовок — нет.

### Врезка: текст обтекает картинку

<a href="assets/seal-crystal.svg"><img align="left" hspace="14" width="120" title="Марка «Кристалл» — открыть исходник SVG" alt="Марка «Кристалл»"></a> Атрибут `align="left"` живёт на самой картинке — и строки абзаца справа обтекают её, как в журнале. Центрирование, наоборот, задаётся обёрткой `<p align="center">` — так сделаны ряды картинок выше. `hspace` оставляет воздух слева и справа (а вот `vspace` санитайзер снимает), `title` показывается при наведении. Обтекание заканчивается очисткой — дальше текст идёт от края:<br clear="all">

Следующая строка начинается уже без обтекания, хотя картинка формально всё ещё «открыта».

### Таблица-раскладка: воздух, ширина и аккордеон в ячейке

<table cellpadding="16" width="100%">
<tr>
<td width="50%" valign="top"><strong>Ячейка с воздухом.</strong> cellpadding оставляет отступ внутри ячеек — санитайзер этот атрибут не снимает. valign прижимает содержимое к верху или низу, ширина ячейки делит раскладку пополам.</td>
<td valign="bottom"><details open><summary><strong>Аккордеон внутри ячейки</strong></summary>Раскрытие живёт прямо в таблице: открой и закрой, страница не меняется. Внутри сырого HTML markdown не обрабатывается — пиши обычный текст и теги.</details></td>
</tr>
</table>

Фона у ячейки нет: `bgcolor` санитайзер снимает — внутри ячейки краску задаёт только картинка. Раскрытие выше живое, не скриншот. А вместо линейки на всю ширину — короткий разделитель с атрибутами, которые тоже прошли проверку: `<hr width="50%" size="4" noshade>`

<hr width="50%" size="4" noshade>

### Видео: запасной путь с атрибутами

Голый URL видео в разделе «Кинолаборатория» GitHub переписывает в свой плеер. Тег `<video>` санитайзер тоже пропускает — остаются `controls` и `width`, а `poster` и `playsinline` снимаются:

```html
<video controls width="640" src="https://github.com/user-attachments/assets/031799d1-740d-4cda-90cf-689513fa9860"></video>
```

Это тот же файл, что уже проигрывается выше; здесь показана форма, которую сохраняет санитайзер, — не второй встроенный плеер.

### Что санитайзер съел — список мифов

| Приём | Что показал прогон API 14.12.2026 |
| --- | --- |
| `<marquee>` | тег удалён, текст остаётся |
| `<center>` | удалён — центрирование только через `align` обёртки |
| `<font color>` | удалён — цвет через формулу выше |
| `<u>` | удалён — подчёркивание через `<ins>` |
| `<abbr title>` | удалён — подсказка работает у `title` ссылок и картинок |
| `<figure>` / `<figcaption>` | удалены — подпись остаётся отдельной строкой |
| `bgcolor` у ячейки | атрибут удалён |
| `vspace` у картинки | атрибут удалён (в отличие от `hspace`) |
| `==так==` | остаётся текстом |
| `loading="lazy"` | атрибут удалён |
| инлайн `<svg>` | удалён — SVG только отдельным файлом |
| `<input type="checkbox">` | удалён — галочки только `- [x]` |
| `style=` и `class=` | удалены |
| `<script>`, `<iframe>`, `<style>` | не удалены, а экранированы в видимый текст |
| `#gh-dark-mode-only` | устарел — тема картинки только через `<picture>` |

### Границы

Теги и атрибуты подтверждены **структурой в ответе Markdown API** — это не контракт: список санитайзера может меняться без объявления. Формулы рисует клиентский скрипт github.com; в приложении и на узком экране раздел может выглядеть иначе. Ничего не подключено: ни внешней картинки, ни сервиса бейджей, ни шрифта — все файлы в этом репозитории. [Полный протокол: три прогона, ответы API и источники](atlas/sanitizer.md).

<!-- sanitizer:end -->

<!-- switchboard:start -->
## Конструктор README без JavaScript

**[Открыть переключаемый конструктор](atlas/switchboard/states/wide-ink-brief.md)** — выбери форму, цвет и объём текста, затем забери готовый Markdown и SVG.

| Начать с чернил | Начать с коралла | Начать с леса |
|---|---|---|
| [Лента](atlas/switchboard/states/wide-ink-brief.md) | [Лента](atlas/switchboard/states/wide-coral-brief.md) | [Лента](atlas/switchboard/states/wide-forest-brief.md) |
| [Плакат](atlas/switchboard/states/stack-ink-brief.md) | [Плакат](atlas/switchboard/states/stack-coral-brief.md) | [Плакат](atlas/switchboard/states/stack-forest-brief.md) |

Это **12 связанных Markdown-страниц**, а не скрытый движок GitHub: каждый выбор открывает другую страницу, сохраняя остальные параметры в её имени. Работают обычные ссылки и «Назад» браузера; ничего не отправляется в Issue, Actions не запускаются, чужой сайт не открывается.

На каждой странице есть настоящий предпросмотр и исходник выбранного фрагмента. Для переноса нужны **два файла**: текст в корневой README и локальная SVG-обложка. Данные не записываются в репозиторий при переключении; приватные поля не собираются.

[Как устроены переходы, что исследовано и где ограничения](atlas/switchboard.md) · [Граф всех состояний JSON](assets/switchboard/states.json). Это гипертекстовый приём поверх GitHub Markdown, не встроенная форма внутри текущего README. Все прежние разделы ниже сохранены.

<!-- switchboard:end -->

<!-- actions-lab:start -->
## GitHub Actions как пульт эксперимента

**[Открыть ручной стенд в Actions](https://github.com/overbaffe1/gitEdit/actions/workflows/native-lab.yml)**. Это нативная страница GitHub с формой **Run workflow**, не нарисованная кнопка в README. Для запуска нужны вход, права записи и разрешённые Actions; workflow должен находиться в default branch.

Выбери расположение точек (`orbit` / `spiral`), число от 12 до 96, палитру и флажок CSV. После **явного запуска** GitHub выделяет runner, создаёт файлы, показывает отчёт в **Summary** и сохраняет скачиваемый **artifact**. Результаты не записываются в Git и не меняют README.

> [!WARNING]
> Второе нажатие **Run workflow** действительно запускает облачные вычисления. Это не бесплатный предпросмотр по определению: действуют политика Actions, квоты и условия оплаты репозитория. Для простого осмотра формы запуск не нужен. В этой работе workflow **не запускался**.

Что здесь можно увидеть нового:

- **Типизированные inputs** — choice, number и boolean в форме GitHub; скрипт повторно проверяет значения.
- **Job Summary** — собственный Markdown-отчёт на странице запуска, не только консольный лог.
- **Artifacts** — SVG, JSON, отчёт и необязательный CSV в скачиваемом архиве. Хранение запрошено на 3 дня; для загрузки нужен вход и доступ, могут действовать ограничения политики.
- **Настоящая ссылка на artifact** появляется из результата upload-action, а не угадывается заранее.

[Локальный образец отчёта — не облачный запуск](assets/actions-lab/example/summary.md) · [Образец SVG](assets/actions-lab/example/drawing.svg) · [Workflow YAML](.github/workflows/native-lab.yml) · [Как работает и какие есть ограничения](atlas/actions-lab.md).

Этот опыт открывается в Actions, не исполняется внутри README. Автотриггеров push/PR/schedule нет. Никакие Actions или настройки оплаты за читателя не включаются; все прежние стенды ниже сохранены.

<!-- actions-lab:end -->

<!-- browser-desk:start -->
## Нажми точку — и GitHub станет редактором

**[Открыть этот репозиторий в VS Code для браузера](https://github.dev/overbaffe1/gitEdit)**. Или на странице репозитория GitHub, вне текстового поля, нажми <kbd>.</kbd>; <kbd>&gt;</kbd> открывает редактор в новой вкладке. **Нужен вход в GitHub.** Это официальный web-editor, не скриншот, не наше приложение и не iframe в README.

Вместо установки IDE и клонирования — дерево настоящих файлов, поиск, подсветка и панель Source Control. Для безопасного опыта достаточно читать код; **Commit & Push не нажимай**. Редактирование создаёт локальные изменения в хранилище браузера, а публикация через Source Control действительно меняет Git.

> [!NOTE]
> **github.dev — не Codespaces:** редактор бесплатный и работает в браузере, но не даёт вычислительной машины, обычного терминала и запуска наших Python-генераторов. Платный codespace здесь не создаётся; не выбирай переход в Codespaces ради этого опыта.

### Три остановки по настоящему коду

В web-editor найди нужный файл через **Go to File** или дерево. В обычном GitHub открой ссылку «Код», затем Symbols и имя функции: переходы к определениям/ссылкам зависят от доступности индексации. «Точные строки» работают как запасной путь без Symbols.

| Что исследовать | Код на активной ветке | Неизменяемый фрагмент | История строк |
|---|---|---|---|
| Геометрия вращаемого STL: `mesh` | [Код](https://github.com/overbaffe1/gitEdit/blob/main/atlas/samples/native_lab/generate.py) | [Точные строки 45–59](https://github.com/overbaffe1/gitEdit/blob/fa5c788fcb2acffe988eb821642a6e8033fd366d/atlas/samples/native_lab/generate.py#L45-L59) | [Blame](https://github.com/overbaffe1/gitEdit/blame/fa5c788fcb2acffe988eb821642a6e8033fd366d/atlas/samples/native_lab/generate.py) |
| Как сшиваются линии рельефа: `contours` | [Код](https://github.com/overbaffe1/gitEdit/blob/main/atlas/samples/contourpress/generate.py) | [Точные строки 25–47](https://github.com/overbaffe1/gitEdit/blob/fa5c788fcb2acffe988eb821642a6e8033fd366d/atlas/samples/contourpress/generate.py#L25-L47) | [Blame](https://github.com/overbaffe1/gitEdit/blame/fa5c788fcb2acffe988eb821642a6e8033fd366d/atlas/samples/contourpress/generate.py) |
| Как устроены ссылки на форму: `links` | [Код](https://github.com/overbaffe1/gitEdit/blob/main/atlas/samples/github_controls/generate.py) | [Точные строки 7–11](https://github.com/overbaffe1/gitEdit/blob/fa5c788fcb2acffe988eb821642a6e8033fd366d/atlas/samples/github_controls/generate.py#L7-L11) | [Blame](https://github.com/overbaffe1/gitEdit/blame/fa5c788fcb2acffe988eb821642a6e8033fd366d/atlas/samples/github_controls/generate.py) |

**Ещё два встроенных приёма:** на странице кода нажми <kbd>y</kbd>, чтобы заменить ссылку на ветку постоянной ссылкой на коммит; <kbd>b</kbd> открывает Blame. Нажатие <kbd>?</kbd> показывает доступные горячие клавиши GitHub. Раскладка, фокус и настройки доступности могут влиять на сочетания.

Номера строк выше **получены из Python AST**, а не набраны вручную. [Маршрут JSON](assets/browser-desk/tour.json) · [Таблица CSV](assets/browser-desk/tour.csv) · [Подробности, приватность черновиков и границы проверки](atlas/browser-desk.md). Внутри README по-прежнему нет исполняемого редактора; ссылка открывает официальный сервис GitHub.

<!-- browser-desk:end -->

<!-- github-controls:start -->
## Пульт GitHub: настоящие поля и визуальный diff

**Ещё две механики платформы, не картинки и не сторонний сайт.** Обе открываются на отдельных страницах GitHub — внутри README произвольную форму или diff-виджет не вставить.

### Покрути не модель, а сам интерфейс

**[Открыть нативную форму-песочницу](https://github.com/overbaffe1/gitEdit/issues/new?template=native-playground.yml)** · [Та же форма с заполненным позывным](https://github.com/overbaffe1/gitEdit/issues/new?template=native-playground.yml&callsign=%D0%9B%D1%83%D0%BD%D0%BD%D1%8B%D0%B9+%D0%B0%D1%80%D1%85%D0%B8%D0%B2%D0%B0%D1%80%D0%B8%D1%83%D1%81). Может понадобиться вход в GitHub. Это переход на страницу создания Issue, **не отправка**.

Там можно реально менять одиночный и множественный выбор, вводить текст и переключать флажки. GitHub строит форму из [этого YAML](.github/ISSUE_TEMPLATE/native-playground.yml), без нашего JavaScript.

1. Выбери поверхность: README, файл или история.
2. Отметь несколько интересных механик и измени текстовое поле.
3. Посмотри на обязательные поля и отдельное подтверждение публикации.
4. **Просто закрой страницу. Для демонстрации отправлять Issue не нужно.**

> [!WARNING]
> Кнопка Create/Submit issue создаст настоящую публичную запись, если проверки пройдены. Не вводи секреты и личные данные, не прикрепляй приватные файлы: вложение может начать загружаться ещё до отправки формы. На сохранение черновика или отсутствие сетевых запросов не рассчитывай.

### Посмотри изменения не в коде, а в готовом документе

**[Открыть настоящий rich diff Markdown](https://github.com/overbaffe1/gitEdit/commit/9e703079cad3adc47a5f40d05337f69e4d430be5)**. В коммите меняется только одна короткая карточка: жирный текст, таблица и нумерованный список. Выбери **Display the rich diff / Rendered**, если этот режим доступен в твоём интерфейсе. Сравни с Source: это те же изменения, но в отформатированном документе, а не в строках Markdown.

[Текущая карточка](assets/github-controls/revision.md) · [Её исходник](assets/github-controls/revision.md?plain=1) · [Что здесь умеет и чего не умеет GitHub](atlas/github-controls.md).

Ни форма, ни rich diff не встроены в эту страницу. Здесь настоящие входы в интерфейсы GitHub; ниже остаются вращаемый STL, карты и Mermaid прямо в README. Старое содержимое не удалено.

<!-- github-controls:end -->

<!-- native-lab:start -->
## GitHub, который можно потрогать

**Здесь — возможности самого GitHub, а не нарисованные кнопки.** Первые блоки работают в README; дальше явно помечено, что откроется на отдельной странице. В стороннем Markdown-просмотрщике вместо них может быть только исходный код.

> [!TIP]
> Начни с модели и карт: тяни мышью, меняй масштаб. Это настоящие встроенные просмотрщики, не GIF. Если блок не загрузился, рядом есть ссылка на отдельный файл.

### 1. Поверни объект — настоящий STL

Перетаскивай модель, приближай колесом, попробуй режим **Wireframe** в панели просмотрщика. Кольцо и кристалл — две раздельные замкнутые компоненты: 78 вершин и 152 треугольника. Это демонстрационная геометрия, не готовое изделие для печати.

```stl
solid native_orbit
  facet normal 0.843610 0.226045 0.487058
    outer loop
      vertex 2.450000 0.000000 0.000000
      vertex 2.121762 1.225000 0.000000
      vertex 1.926907 1.112500 0.389711
    endloop
  endfacet
  facet normal 0.843610 0.226045 0.487058
    outer loop
      vertex 2.450000 0.000000 0.000000
      vertex 1.926907 1.112500 0.389711
      vertex 2.225000 0.000000 0.389711
    endloop
  endfacet
  facet normal 0.000000 0.000000 1.000000
    outer loop
      vertex 2.225000 0.000000 0.389711
      vertex 1.926907 1.112500 0.389711
      vertex 1.537195 0.887500 0.389711
    endloop
  endfacet
  facet normal 0.000000 0.000000 1.000000
    outer loop
      vertex 2.225000 0.000000 0.389711
      vertex 1.537195 0.887500 0.389711
      vertex 1.775000 0.000000 0.389711
    endloop
  endfacet
  facet normal -0.843610 -0.226045 0.487058
    outer loop
      vertex 1.775000 0.000000 0.389711
      vertex 1.537195 0.887500 0.389711
      vertex 1.342339 0.775000 0.000000
    endloop
  endfacet
  facet normal -0.843610 -0.226045 0.487058
    outer loop
      vertex 1.775000 0.000000 0.389711
      vertex 1.342339 0.775000 0.000000
      vertex 1.550000 0.000000 0.000000
    endloop
  endfacet
  facet normal -0.843610 -0.226045 -0.487058
    outer loop
      vertex 1.550000 0.000000 0.000000
      vertex 1.342339 0.775000 0.000000
      vertex 1.537195 0.887500 -0.389711
    endloop
  endfacet
  facet normal -0.843610 -0.226045 -0.487058
    outer loop
      vertex 1.550000 0.000000 0.000000
      vertex 1.537195 0.887500 -0.389711
      vertex 1.775000 0.000000 -0.389711
    endloop
  endfacet
  facet normal -0.000000 -0.000000 -1.000000
    outer loop
      vertex 1.775000 0.000000 -0.389711
      vertex 1.537195 0.887500 -0.389711
      vertex 1.926907 1.112500 -0.389711
    endloop
  endfacet
  facet normal -0.000000 -0.000000 -1.000000
    outer loop
      vertex 1.775000 0.000000 -0.389711
      vertex 1.926907 1.112500 -0.389711
      vertex 2.225000 0.000000 -0.389711
    endloop
  endfacet
  facet normal 0.843610 0.226045 -0.487058
    outer loop
      vertex 2.225000 0.000000 -0.389711
      vertex 1.926907 1.112500 -0.389711
      vertex 2.121762 1.225000 0.000000
    endloop
  endfacet
  facet normal 0.843610 0.226045 -0.487058
    outer loop
      vertex 2.225000 0.000000 -0.389711
      vertex 2.121762 1.225000 0.000000
      vertex 2.450000 0.000000 0.000000
    endloop
  endfacet
  facet normal 0.617565 0.617565 0.487058
    outer loop
      vertex 2.121762 1.225000 0.000000
      vertex 1.225000 2.121762 0.000000
      vertex 1.112500 1.926907 0.389711
    endloop
  endfacet
  facet normal 0.617565 0.617565 0.487058
    outer loop
      vertex 2.121762 1.225000 0.000000
      vertex 1.112500 1.926907 0.389711
      vertex 1.926907 1.112500 0.389711
    endloop
  endfacet
  facet normal 0.000000 0.000000 1.000000
    outer loop
      vertex 1.926907 1.112500 0.389711
      vertex 1.112500 1.926907 0.389711
      vertex 0.887500 1.537195 0.389711
    endloop
  endfacet
  facet normal 0.000000 0.000000 1.000000
    outer loop
      vertex 1.926907 1.112500 0.389711
      vertex 0.887500 1.537195 0.389711
      vertex 1.537195 0.887500 0.389711
    endloop
  endfacet
  facet normal -0.617565 -0.617565 0.487058
    outer loop
      vertex 1.537195 0.887500 0.389711
      vertex 0.887500 1.537195 0.389711
      vertex 0.775000 1.342339 0.000000
    endloop
  endfacet
  facet normal -0.617565 -0.617565 0.487058
    outer loop
      vertex 1.537195 0.887500 0.389711
      vertex 0.775000 1.342339 0.000000
      vertex 1.342339 0.775000 0.000000
    endloop
  endfacet
  facet normal -0.617565 -0.617565 -0.487058
    outer loop
      vertex 1.342339 0.775000 0.000000
      vertex 0.775000 1.342339 0.000000
      vertex 0.887500 1.537195 -0.389711
    endloop
  endfacet
  facet normal -0.617565 -0.617565 -0.487058
    outer loop
      vertex 1.342339 0.775000 0.000000
      vertex 0.887500 1.537195 -0.389711
      vertex 1.537195 0.887500 -0.389711
    endloop
  endfacet
  facet normal -0.000000 -0.000000 -1.000000
    outer loop
      vertex 1.537195 0.887500 -0.389711
      vertex 0.887500 1.537195 -0.389711
      vertex 1.112500 1.926907 -0.389711
    endloop
  endfacet
  facet normal -0.000000 -0.000000 -1.000000
    outer loop
      vertex 1.537195 0.887500 -0.389711
      vertex 1.112500 1.926907 -0.389711
      vertex 1.926907 1.112500 -0.389711
    endloop
  endfacet
  facet normal 0.617565 0.617565 -0.487058
    outer loop
      vertex 1.926907 1.112500 -0.389711
      vertex 1.112500 1.926907 -0.389711
      vertex 1.225000 2.121762 0.000000
    endloop
  endfacet
  facet normal 0.617565 0.617565 -0.487058
    outer loop
      vertex 1.926907 1.112500 -0.389711
      vertex 1.225000 2.121762 0.000000
      vertex 2.121762 1.225000 0.000000
    endloop
  endfacet
  facet normal 0.226045 0.843610 0.487058
    outer loop
      vertex 1.225000 2.121762 0.000000
      vertex 0.000000 2.450000 0.000000
      vertex 0.000000 2.225000 0.389711
    endloop
  endfacet
  facet normal 0.226045 0.843610 0.487058
    outer loop
      vertex 1.225000 2.121762 0.000000
      vertex 0.000000 2.225000 0.389711
      vertex 1.112500 1.926907 0.389711
    endloop
  endfacet
  facet normal 0.000000 0.000000 1.000000
    outer loop
      vertex 1.112500 1.926907 0.389711
      vertex 0.000000 2.225000 0.389711
      vertex 0.000000 1.775000 0.389711
    endloop
  endfacet
  facet normal 0.000000 0.000000 1.000000
    outer loop
      vertex 1.112500 1.926907 0.389711
      vertex 0.000000 1.775000 0.389711
      vertex 0.887500 1.537195 0.389711
    endloop
  endfacet
  facet normal -0.226045 -0.843610 0.487058
    outer loop
      vertex 0.887500 1.537195 0.389711
      vertex 0.000000 1.775000 0.389711
      vertex 0.000000 1.550000 0.000000
    endloop
  endfacet
  facet normal -0.226045 -0.843610 0.487058
    outer loop
      vertex 0.887500 1.537195 0.389711
      vertex 0.000000 1.550000 0.000000
      vertex 0.775000 1.342339 0.000000
    endloop
  endfacet
  facet normal -0.226045 -0.843610 -0.487058
    outer loop
      vertex 0.775000 1.342339 0.000000
      vertex 0.000000 1.550000 0.000000
      vertex 0.000000 1.775000 -0.389711
    endloop
  endfacet
  facet normal -0.226045 -0.843610 -0.487058
    outer loop
      vertex 0.775000 1.342339 0.000000
      vertex 0.000000 1.775000 -0.389711
      vertex 0.887500 1.537195 -0.389711
    endloop
  endfacet
  facet normal -0.000000 -0.000000 -1.000000
    outer loop
      vertex 0.887500 1.537195 -0.389711
      vertex 0.000000 1.775000 -0.389711
      vertex 0.000000 2.225000 -0.389711
    endloop
  endfacet
  facet normal -0.000000 -0.000000 -1.000000
    outer loop
      vertex 0.887500 1.537195 -0.389711
      vertex 0.000000 2.225000 -0.389711
      vertex 1.112500 1.926907 -0.389711
    endloop
  endfacet
  facet normal 0.226045 0.843610 -0.487058
    outer loop
      vertex 1.112500 1.926907 -0.389711
      vertex 0.000000 2.225000 -0.389711
      vertex 0.000000 2.450000 0.000000
    endloop
  endfacet
  facet normal 0.226045 0.843610 -0.487058
    outer loop
      vertex 1.112500 1.926907 -0.389711
      vertex 0.000000 2.450000 0.000000
      vertex 1.225000 2.121762 0.000000
    endloop
  endfacet
  facet normal -0.226045 0.843610 0.487058
    outer loop
      vertex 0.000000 2.450000 0.000000
      vertex -1.225000 2.121762 0.000000
      vertex -1.112500 1.926907 0.389711
    endloop
  endfacet
  facet normal -0.226045 0.843610 0.487058
    outer loop
      vertex 0.000000 2.450000 0.000000
      vertex -1.112500 1.926907 0.389711
      vertex 0.000000 2.225000 0.389711
    endloop
  endfacet
  facet normal -0.000000 0.000000 1.000000
    outer loop
      vertex 0.000000 2.225000 0.389711
      vertex -1.112500 1.926907 0.389711
      vertex -0.887500 1.537195 0.389711
    endloop
  endfacet
  facet normal -0.000000 0.000000 1.000000
    outer loop
      vertex 0.000000 2.225000 0.389711
      vertex -0.887500 1.537195 0.389711
      vertex 0.000000 1.775000 0.389711
    endloop
  endfacet
  facet normal 0.226045 -0.843610 0.487058
    outer loop
      vertex 0.000000 1.775000 0.389711
      vertex -0.887500 1.537195 0.389711
      vertex -0.775000 1.342339 0.000000
    endloop
  endfacet
  facet normal 0.226045 -0.843610 0.487058
    outer loop
      vertex 0.000000 1.775000 0.389711
      vertex -0.775000 1.342339 0.000000
      vertex 0.000000 1.550000 0.000000
    endloop
  endfacet
  facet normal 0.226045 -0.843610 -0.487058
    outer loop
      vertex 0.000000 1.550000 0.000000
      vertex -0.775000 1.342339 0.000000
      vertex -0.887500 1.537195 -0.389711
    endloop
  endfacet
  facet normal 0.226045 -0.843610 -0.487058
    outer loop
      vertex 0.000000 1.550000 0.000000
      vertex -0.887500 1.537195 -0.389711
      vertex 0.000000 1.775000 -0.389711
    endloop
  endfacet
  facet normal 0.000000 -0.000000 -1.000000
    outer loop
      vertex 0.000000 1.775000 -0.389711
      vertex -0.887500 1.537195 -0.389711
      vertex -1.112500 1.926907 -0.389711
    endloop
  endfacet
  facet normal 0.000000 -0.000000 -1.000000
    outer loop
      vertex 0.000000 1.775000 -0.389711
      vertex -1.112500 1.926907 -0.389711
      vertex 0.000000 2.225000 -0.389711
    endloop
  endfacet
  facet normal -0.226045 0.843610 -0.487058
    outer loop
      vertex 0.000000 2.225000 -0.389711
      vertex -1.112500 1.926907 -0.389711
      vertex -1.225000 2.121762 0.000000
    endloop
  endfacet
  facet normal -0.226045 0.843610 -0.487058
    outer loop
      vertex 0.000000 2.225000 -0.389711
      vertex -1.225000 2.121762 0.000000
      vertex 0.000000 2.450000 0.000000
    endloop
  endfacet
  facet normal -0.617565 0.617565 0.487058
    outer loop
      vertex -1.225000 2.121762 0.000000
      vertex -2.121762 1.225000 0.000000
      vertex -1.926907 1.112500 0.389711
    endloop
  endfacet
  facet normal -0.617565 0.617565 0.487058
    outer loop
      vertex -1.225000 2.121762 0.000000
      vertex -1.926907 1.112500 0.389711
      vertex -1.112500 1.926907 0.389711
    endloop
  endfacet
  facet normal -0.000000 0.000000 1.000000
    outer loop
      vertex -1.112500 1.926907 0.389711
      vertex -1.926907 1.112500 0.389711
      vertex -1.537195 0.887500 0.389711
    endloop
  endfacet
  facet normal -0.000000 0.000000 1.000000
    outer loop
      vertex -1.112500 1.926907 0.389711
      vertex -1.537195 0.887500 0.389711
      vertex -0.887500 1.537195 0.389711
    endloop
  endfacet
  facet normal 0.617565 -0.617565 0.487058
    outer loop
      vertex -0.887500 1.537195 0.389711
      vertex -1.537195 0.887500 0.389711
      vertex -1.342339 0.775000 0.000000
    endloop
  endfacet
  facet normal 0.617565 -0.617565 0.487058
    outer loop
      vertex -0.887500 1.537195 0.389711
      vertex -1.342339 0.775000 0.000000
      vertex -0.775000 1.342339 0.000000
    endloop
  endfacet
  facet normal 0.617565 -0.617565 -0.487058
    outer loop
      vertex -0.775000 1.342339 0.000000
      vertex -1.342339 0.775000 0.000000
      vertex -1.537195 0.887500 -0.389711
    endloop
  endfacet
  facet normal 0.617565 -0.617565 -0.487058
    outer loop
      vertex -0.775000 1.342339 0.000000
      vertex -1.537195 0.887500 -0.389711
      vertex -0.887500 1.537195 -0.389711
    endloop
  endfacet
  facet normal 0.000000 -0.000000 -1.000000
    outer loop
      vertex -0.887500 1.537195 -0.389711
      vertex -1.537195 0.887500 -0.389711
      vertex -1.926907 1.112500 -0.389711
    endloop
  endfacet
  facet normal 0.000000 -0.000000 -1.000000
    outer loop
      vertex -0.887500 1.537195 -0.389711
      vertex -1.926907 1.112500 -0.389711
      vertex -1.112500 1.926907 -0.389711
    endloop
  endfacet
  facet normal -0.617565 0.617565 -0.487058
    outer loop
      vertex -1.112500 1.926907 -0.389711
      vertex -1.926907 1.112500 -0.389711
      vertex -2.121762 1.225000 0.000000
    endloop
  endfacet
  facet normal -0.617565 0.617565 -0.487058
    outer loop
      vertex -1.112500 1.926907 -0.389711
      vertex -2.121762 1.225000 0.000000
      vertex -1.225000 2.121762 0.000000
    endloop
  endfacet
  facet normal -0.843610 0.226045 0.487058
    outer loop
      vertex -2.121762 1.225000 0.000000
      vertex -2.450000 0.000000 0.000000
      vertex -2.225000 0.000000 0.389711
    endloop
  endfacet
  facet normal -0.843610 0.226045 0.487058
    outer loop
      vertex -2.121762 1.225000 0.000000
      vertex -2.225000 0.000000 0.389711
      vertex -1.926907 1.112500 0.389711
    endloop
  endfacet
  facet normal -0.000000 0.000000 1.000000
    outer loop
      vertex -1.926907 1.112500 0.389711
      vertex -2.225000 0.000000 0.389711
      vertex -1.775000 0.000000 0.389711
    endloop
  endfacet
  facet normal -0.000000 0.000000 1.000000
    outer loop
      vertex -1.926907 1.112500 0.389711
      vertex -1.775000 0.000000 0.389711
      vertex -1.537195 0.887500 0.389711
    endloop
  endfacet
  facet normal 0.843610 -0.226045 0.487058
    outer loop
      vertex -1.537195 0.887500 0.389711
      vertex -1.775000 0.000000 0.389711
      vertex -1.550000 0.000000 0.000000
    endloop
  endfacet
  facet normal 0.843610 -0.226045 0.487058
    outer loop
      vertex -1.537195 0.887500 0.389711
      vertex -1.550000 0.000000 0.000000
      vertex -1.342339 0.775000 0.000000
    endloop
  endfacet
  facet normal 0.843610 -0.226045 -0.487058
    outer loop
      vertex -1.342339 0.775000 0.000000
      vertex -1.550000 0.000000 0.000000
      vertex -1.775000 0.000000 -0.389711
    endloop
  endfacet
  facet normal 0.843610 -0.226045 -0.487058
    outer loop
      vertex -1.342339 0.775000 0.000000
      vertex -1.775000 0.000000 -0.389711
      vertex -1.537195 0.887500 -0.389711
    endloop
  endfacet
  facet normal 0.000000 -0.000000 -1.000000
    outer loop
      vertex -1.537195 0.887500 -0.389711
      vertex -1.775000 0.000000 -0.389711
      vertex -2.225000 0.000000 -0.389711
    endloop
  endfacet
  facet normal 0.000000 -0.000000 -1.000000
    outer loop
      vertex -1.537195 0.887500 -0.389711
      vertex -2.225000 0.000000 -0.389711
      vertex -1.926907 1.112500 -0.389711
    endloop
  endfacet
  facet normal -0.843610 0.226045 -0.487058
    outer loop
      vertex -1.926907 1.112500 -0.389711
      vertex -2.225000 0.000000 -0.389711
      vertex -2.450000 0.000000 0.000000
    endloop
  endfacet
  facet normal -0.843610 0.226045 -0.487058
    outer loop
      vertex -1.926907 1.112500 -0.389711
      vertex -2.450000 0.000000 0.000000
      vertex -2.121762 1.225000 0.000000
    endloop
  endfacet
  facet normal -0.843610 -0.226045 0.487058
    outer loop
      vertex -2.450000 0.000000 0.000000
      vertex -2.121762 -1.225000 0.000000
      vertex -1.926907 -1.112500 0.389711
    endloop
  endfacet
  facet normal -0.843610 -0.226045 0.487058
    outer loop
      vertex -2.450000 0.000000 0.000000
      vertex -1.926907 -1.112500 0.389711
      vertex -2.225000 0.000000 0.389711
    endloop
  endfacet
  facet normal -0.000000 -0.000000 1.000000
    outer loop
      vertex -2.225000 0.000000 0.389711
      vertex -1.926907 -1.112500 0.389711
      vertex -1.537195 -0.887500 0.389711
    endloop
  endfacet
  facet normal -0.000000 -0.000000 1.000000
    outer loop
      vertex -2.225000 0.000000 0.389711
      vertex -1.537195 -0.887500 0.389711
      vertex -1.775000 0.000000 0.389711
    endloop
  endfacet
  facet normal 0.843610 0.226045 0.487058
    outer loop
      vertex -1.775000 0.000000 0.389711
      vertex -1.537195 -0.887500 0.389711
      vertex -1.342339 -0.775000 0.000000
    endloop
  endfacet
  facet normal 0.843610 0.226045 0.487058
    outer loop
      vertex -1.775000 0.000000 0.389711
      vertex -1.342339 -0.775000 0.000000
      vertex -1.550000 0.000000 0.000000
    endloop
  endfacet
  facet normal 0.843610 0.226045 -0.487058
    outer loop
      vertex -1.550000 0.000000 0.000000
      vertex -1.342339 -0.775000 0.000000
      vertex -1.537195 -0.887500 -0.389711
    endloop
  endfacet
  facet normal 0.843610 0.226045 -0.487058
    outer loop
      vertex -1.550000 0.000000 0.000000
      vertex -1.537195 -0.887500 -0.389711
      vertex -1.775000 0.000000 -0.389711
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex -1.775000 0.000000 -0.389711
      vertex -1.537195 -0.887500 -0.389711
      vertex -1.926907 -1.112500 -0.389711
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex -1.775000 0.000000 -0.389711
      vertex -1.926907 -1.112500 -0.389711
      vertex -2.225000 0.000000 -0.389711
    endloop
  endfacet
  facet normal -0.843610 -0.226045 -0.487058
    outer loop
      vertex -2.225000 0.000000 -0.389711
      vertex -1.926907 -1.112500 -0.389711
      vertex -2.121762 -1.225000 0.000000
    endloop
  endfacet
  facet normal -0.843610 -0.226045 -0.487058
    outer loop
      vertex -2.225000 0.000000 -0.389711
      vertex -2.121762 -1.225000 0.000000
      vertex -2.450000 0.000000 0.000000
    endloop
  endfacet
  facet normal -0.617565 -0.617565 0.487058
    outer loop
      vertex -2.121762 -1.225000 0.000000
      vertex -1.225000 -2.121762 0.000000
      vertex -1.112500 -1.926907 0.389711
    endloop
  endfacet
  facet normal -0.617565 -0.617565 0.487058
    outer loop
      vertex -2.121762 -1.225000 0.000000
      vertex -1.112500 -1.926907 0.389711
      vertex -1.926907 -1.112500 0.389711
    endloop
  endfacet
  facet normal -0.000000 -0.000000 1.000000
    outer loop
      vertex -1.926907 -1.112500 0.389711
      vertex -1.112500 -1.926907 0.389711
      vertex -0.887500 -1.537195 0.389711
    endloop
  endfacet
  facet normal -0.000000 -0.000000 1.000000
    outer loop
      vertex -1.926907 -1.112500 0.389711
      vertex -0.887500 -1.537195 0.389711
      vertex -1.537195 -0.887500 0.389711
    endloop
  endfacet
  facet normal 0.617565 0.617565 0.487058
    outer loop
      vertex -1.537195 -0.887500 0.389711
      vertex -0.887500 -1.537195 0.389711
      vertex -0.775000 -1.342339 0.000000
    endloop
  endfacet
  facet normal 0.617565 0.617565 0.487058
    outer loop
      vertex -1.537195 -0.887500 0.389711
      vertex -0.775000 -1.342339 0.000000
      vertex -1.342339 -0.775000 0.000000
    endloop
  endfacet
  facet normal 0.617565 0.617565 -0.487058
    outer loop
      vertex -1.342339 -0.775000 0.000000
      vertex -0.775000 -1.342339 0.000000
      vertex -0.887500 -1.537195 -0.389711
    endloop
  endfacet
  facet normal 0.617565 0.617565 -0.487058
    outer loop
      vertex -1.342339 -0.775000 0.000000
      vertex -0.887500 -1.537195 -0.389711
      vertex -1.537195 -0.887500 -0.389711
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex -1.537195 -0.887500 -0.389711
      vertex -0.887500 -1.537195 -0.389711
      vertex -1.112500 -1.926907 -0.389711
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex -1.537195 -0.887500 -0.389711
      vertex -1.112500 -1.926907 -0.389711
      vertex -1.926907 -1.112500 -0.389711
    endloop
  endfacet
  facet normal -0.617565 -0.617565 -0.487058
    outer loop
      vertex -1.926907 -1.112500 -0.389711
      vertex -1.112500 -1.926907 -0.389711
      vertex -1.225000 -2.121762 0.000000
    endloop
  endfacet
  facet normal -0.617565 -0.617565 -0.487058
    outer loop
      vertex -1.926907 -1.112500 -0.389711
      vertex -1.225000 -2.121762 0.000000
      vertex -2.121762 -1.225000 0.000000
    endloop
  endfacet
  facet normal -0.226045 -0.843610 0.487058
    outer loop
      vertex -1.225000 -2.121762 0.000000
      vertex -0.000000 -2.450000 0.000000
      vertex -0.000000 -2.225000 0.389711
    endloop
  endfacet
  facet normal -0.226045 -0.843610 0.487058
    outer loop
      vertex -1.225000 -2.121762 0.000000
      vertex -0.000000 -2.225000 0.389711
      vertex -1.112500 -1.926907 0.389711
    endloop
  endfacet
  facet normal -0.000000 -0.000000 1.000000
    outer loop
      vertex -1.112500 -1.926907 0.389711
      vertex -0.000000 -2.225000 0.389711
      vertex -0.000000 -1.775000 0.389711
    endloop
  endfacet
  facet normal -0.000000 -0.000000 1.000000
    outer loop
      vertex -1.112500 -1.926907 0.389711
      vertex -0.000000 -1.775000 0.389711
      vertex -0.887500 -1.537195 0.389711
    endloop
  endfacet
  facet normal 0.226045 0.843610 0.487058
    outer loop
      vertex -0.887500 -1.537195 0.389711
      vertex -0.000000 -1.775000 0.389711
      vertex -0.000000 -1.550000 0.000000
    endloop
  endfacet
  facet normal 0.226045 0.843610 0.487058
    outer loop
      vertex -0.887500 -1.537195 0.389711
      vertex -0.000000 -1.550000 0.000000
      vertex -0.775000 -1.342339 0.000000
    endloop
  endfacet
  facet normal 0.226045 0.843610 -0.487058
    outer loop
      vertex -0.775000 -1.342339 0.000000
      vertex -0.000000 -1.550000 0.000000
      vertex -0.000000 -1.775000 -0.389711
    endloop
  endfacet
  facet normal 0.226045 0.843610 -0.487058
    outer loop
      vertex -0.775000 -1.342339 0.000000
      vertex -0.000000 -1.775000 -0.389711
      vertex -0.887500 -1.537195 -0.389711
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex -0.887500 -1.537195 -0.389711
      vertex -0.000000 -1.775000 -0.389711
      vertex -0.000000 -2.225000 -0.389711
    endloop
  endfacet
  facet normal 0.000000 0.000000 -1.000000
    outer loop
      vertex -0.887500 -1.537195 -0.389711
      vertex -0.000000 -2.225000 -0.389711
      vertex -1.112500 -1.926907 -0.389711
    endloop
  endfacet
  facet normal -0.226045 -0.843610 -0.487058
    outer loop
      vertex -1.112500 -1.926907 -0.389711
      vertex -0.000000 -2.225000 -0.389711
      vertex -0.000000 -2.450000 0.000000
    endloop
  endfacet
  facet normal -0.226045 -0.843610 -0.487058
    outer loop
      vertex -1.112500 -1.926907 -0.389711
      vertex -0.000000 -2.450000 0.000000
      vertex -1.225000 -2.121762 0.000000
    endloop
  endfacet
  facet normal 0.226045 -0.843610 0.487058
    outer loop
      vertex -0.000000 -2.450000 0.000000
      vertex 1.225000 -2.121762 0.000000
      vertex 1.112500 -1.926907 0.389711
    endloop
  endfacet
  facet normal 0.226045 -0.843610 0.487058
    outer loop
      vertex -0.000000 -2.450000 0.000000
      vertex 1.112500 -1.926907 0.389711
      vertex -0.000000 -2.225000 0.389711
    endloop
  endfacet
  facet normal 0.000000 -0.000000 1.000000
    outer loop
      vertex -0.000000 -2.225000 0.389711
      vertex 1.112500 -1.926907 0.389711
      vertex 0.887500 -1.537195 0.389711
    endloop
  endfacet
  facet normal 0.000000 -0.000000 1.000000
    outer loop
      vertex -0.000000 -2.225000 0.389711
      vertex 0.887500 -1.537195 0.389711
      vertex -0.000000 -1.775000 0.389711
    endloop
  endfacet
  facet normal -0.226045 0.843610 0.487058
    outer loop
      vertex -0.000000 -1.775000 0.389711
      vertex 0.887500 -1.537195 0.389711
      vertex 0.775000 -1.342339 0.000000
    endloop
  endfacet
  facet normal -0.226045 0.843610 0.487058
    outer loop
      vertex -0.000000 -1.775000 0.389711
      vertex 0.775000 -1.342339 0.000000
      vertex -0.000000 -1.550000 0.000000
    endloop
  endfacet
  facet normal -0.226045 0.843610 -0.487058
    outer loop
      vertex -0.000000 -1.550000 0.000000
      vertex 0.775000 -1.342339 0.000000
      vertex 0.887500 -1.537195 -0.389711
    endloop
  endfacet
  facet normal -0.226045 0.843610 -0.487058
    outer loop
      vertex -0.000000 -1.550000 0.000000
      vertex 0.887500 -1.537195 -0.389711
      vertex -0.000000 -1.775000 -0.389711
    endloop
  endfacet
  facet normal -0.000000 0.000000 -1.000000
    outer loop
      vertex -0.000000 -1.775000 -0.389711
      vertex 0.887500 -1.537195 -0.389711
      vertex 1.112500 -1.926907 -0.389711
    endloop
  endfacet
  facet normal -0.000000 0.000000 -1.000000
    outer loop
      vertex -0.000000 -1.775000 -0.389711
      vertex 1.112500 -1.926907 -0.389711
      vertex -0.000000 -2.225000 -0.389711
    endloop
  endfacet
  facet normal 0.226045 -0.843610 -0.487058
    outer loop
      vertex -0.000000 -2.225000 -0.389711
      vertex 1.112500 -1.926907 -0.389711
      vertex 1.225000 -2.121762 0.000000
    endloop
  endfacet
  facet normal 0.226045 -0.843610 -0.487058
    outer loop
      vertex -0.000000 -2.225000 -0.389711
      vertex 1.225000 -2.121762 0.000000
      vertex -0.000000 -2.450000 0.000000
    endloop
  endfacet
  facet normal 0.617565 -0.617565 0.487058
    outer loop
      vertex 1.225000 -2.121762 0.000000
      vertex 2.121762 -1.225000 0.000000
      vertex 1.926907 -1.112500 0.389711
    endloop
  endfacet
  facet normal 0.617565 -0.617565 0.487058
    outer loop
      vertex 1.225000 -2.121762 0.000000
      vertex 1.926907 -1.112500 0.389711
      vertex 1.112500 -1.926907 0.389711
    endloop
  endfacet
  facet normal 0.000000 -0.000000 1.000000
    outer loop
      vertex 1.112500 -1.926907 0.389711
      vertex 1.926907 -1.112500 0.389711
      vertex 1.537195 -0.887500 0.389711
    endloop
  endfacet
  facet normal 0.000000 -0.000000 1.000000
    outer loop
      vertex 1.112500 -1.926907 0.389711
      vertex 1.537195 -0.887500 0.389711
      vertex 0.887500 -1.537195 0.389711
    endloop
  endfacet
  facet normal -0.617565 0.617565 0.487058
    outer loop
      vertex 0.887500 -1.537195 0.389711
      vertex 1.537195 -0.887500 0.389711
      vertex 1.342339 -0.775000 0.000000
    endloop
  endfacet
  facet normal -0.617565 0.617565 0.487058
    outer loop
      vertex 0.887500 -1.537195 0.389711
      vertex 1.342339 -0.775000 0.000000
      vertex 0.775000 -1.342339 0.000000
    endloop
  endfacet
  facet normal -0.617565 0.617565 -0.487058
    outer loop
      vertex 0.775000 -1.342339 0.000000
      vertex 1.342339 -0.775000 0.000000
      vertex 1.537195 -0.887500 -0.389711
    endloop
  endfacet
  facet normal -0.617565 0.617565 -0.487058
    outer loop
      vertex 0.775000 -1.342339 0.000000
      vertex 1.537195 -0.887500 -0.389711
      vertex 0.887500 -1.537195 -0.389711
    endloop
  endfacet
  facet normal -0.000000 0.000000 -1.000000
    outer loop
      vertex 0.887500 -1.537195 -0.389711
      vertex 1.537195 -0.887500 -0.389711
      vertex 1.926907 -1.112500 -0.389711
    endloop
  endfacet
  facet normal -0.000000 0.000000 -1.000000
    outer loop
      vertex 0.887500 -1.537195 -0.389711
      vertex 1.926907 -1.112500 -0.389711
      vertex 1.112500 -1.926907 -0.389711
    endloop
  endfacet
  facet normal 0.617565 -0.617565 -0.487058
    outer loop
      vertex 1.112500 -1.926907 -0.389711
      vertex 1.926907 -1.112500 -0.389711
      vertex 2.121762 -1.225000 0.000000
    endloop
  endfacet
  facet normal 0.617565 -0.617565 -0.487058
    outer loop
      vertex 1.112500 -1.926907 -0.389711
      vertex 2.121762 -1.225000 0.000000
      vertex 1.225000 -2.121762 0.000000
    endloop
  endfacet
  facet normal 0.843610 -0.226045 0.487058
    outer loop
      vertex 2.121762 -1.225000 0.000000
      vertex 2.450000 0.000000 0.000000
      vertex 2.225000 0.000000 0.389711
    endloop
  endfacet
  facet normal 0.843610 -0.226045 0.487058
    outer loop
      vertex 2.121762 -1.225000 0.000000
      vertex 2.225000 0.000000 0.389711
      vertex 1.926907 -1.112500 0.389711
    endloop
  endfacet
  facet normal 0.000000 -0.000000 1.000000
    outer loop
      vertex 1.926907 -1.112500 0.389711
      vertex 2.225000 0.000000 0.389711
      vertex 1.775000 0.000000 0.389711
    endloop
  endfacet
  facet normal 0.000000 -0.000000 1.000000
    outer loop
      vertex 1.926907 -1.112500 0.389711
      vertex 1.775000 0.000000 0.389711
      vertex 1.537195 -0.887500 0.389711
    endloop
  endfacet
  facet normal -0.843610 0.226045 0.487058
    outer loop
      vertex 1.537195 -0.887500 0.389711
      vertex 1.775000 0.000000 0.389711
      vertex 1.550000 0.000000 0.000000
    endloop
  endfacet
  facet normal -0.843610 0.226045 0.487058
    outer loop
      vertex 1.537195 -0.887500 0.389711
      vertex 1.550000 0.000000 0.000000
      vertex 1.342339 -0.775000 0.000000
    endloop
  endfacet
  facet normal -0.843610 0.226045 -0.487058
    outer loop
      vertex 1.342339 -0.775000 0.000000
      vertex 1.550000 0.000000 0.000000
      vertex 1.775000 0.000000 -0.389711
    endloop
  endfacet
  facet normal -0.843610 0.226045 -0.487058
    outer loop
      vertex 1.342339 -0.775000 0.000000
      vertex 1.775000 0.000000 -0.389711
      vertex 1.537195 -0.887500 -0.389711
    endloop
  endfacet
  facet normal -0.000000 0.000000 -1.000000
    outer loop
      vertex 1.537195 -0.887500 -0.389711
      vertex 1.775000 0.000000 -0.389711
      vertex 2.225000 0.000000 -0.389711
    endloop
  endfacet
  facet normal -0.000000 0.000000 -1.000000
    outer loop
      vertex 1.537195 -0.887500 -0.389711
      vertex 2.225000 0.000000 -0.389711
      vertex 1.926907 -1.112500 -0.389711
    endloop
  endfacet
  facet normal 0.843610 -0.226045 -0.487058
    outer loop
      vertex 1.926907 -1.112500 -0.389711
      vertex 2.225000 0.000000 -0.389711
      vertex 2.450000 0.000000 0.000000
    endloop
  endfacet
  facet normal 0.843610 -0.226045 -0.487058
    outer loop
      vertex 1.926907 -1.112500 -0.389711
      vertex 2.450000 0.000000 0.000000
      vertex 2.121762 -1.225000 0.000000
    endloop
  endfacet
  facet normal 0.648381 0.648381 0.399004
    outer loop
      vertex 0.000000 0.000000 1.300000
      vertex 0.800000 0.000000 0.000000
      vertex 0.000000 0.800000 0.000000
    endloop
  endfacet
  facet normal 0.648381 0.648381 -0.399004
    outer loop
      vertex 0.000000 0.000000 -1.300000
      vertex 0.000000 0.800000 0.000000
      vertex 0.800000 0.000000 0.000000
    endloop
  endfacet
  facet normal -0.648381 0.648381 0.399004
    outer loop
      vertex 0.000000 0.000000 1.300000
      vertex 0.000000 0.800000 0.000000
      vertex -0.800000 0.000000 0.000000
    endloop
  endfacet
  facet normal -0.648381 0.648381 -0.399004
    outer loop
      vertex 0.000000 0.000000 -1.300000
      vertex -0.800000 0.000000 0.000000
      vertex 0.000000 0.800000 0.000000
    endloop
  endfacet
  facet normal -0.648381 -0.648381 0.399004
    outer loop
      vertex 0.000000 0.000000 1.300000
      vertex -0.800000 0.000000 0.000000
      vertex 0.000000 -0.800000 0.000000
    endloop
  endfacet
  facet normal -0.648381 -0.648381 -0.399004
    outer loop
      vertex 0.000000 0.000000 -1.300000
      vertex 0.000000 -0.800000 0.000000
      vertex -0.800000 0.000000 0.000000
    endloop
  endfacet
  facet normal 0.648381 -0.648381 0.399004
    outer loop
      vertex 0.000000 0.000000 1.300000
      vertex 0.000000 -0.800000 0.000000
      vertex 0.800000 0.000000 0.000000
    endloop
  endfacet
  facet normal 0.648381 -0.648381 -0.399004
    outer loop
      vertex 0.000000 0.000000 -1.300000
      vertex 0.800000 0.000000 0.000000
      vertex 0.000000 -0.800000 0.000000
    endloop
  endfacet
endsolid native_orbit
```

[Открыть ту же модель отдельным STL](assets/native-lab/orbit.stl) · [Как устроен стенд и его ограничения](atlas/native-lab.md). Для 3D нужен работающий WebGL в браузере.

### 2. Подвигай карту — GeoJSON прямо здесь

Попробуй масштабирование и перетаскивание. Точки и ломаная **условные**, это не проверенный туристический маршрут. Подложка загружается картографическим просмотрщиком GitHub, не нашим кодом.

```geojson
{
  "type": "FeatureCollection",
  "features": [
    {"type": "Feature", "properties": {"title": "Условная точка A"}, "geometry": {"type": "Point", "coordinates": [-19.10, 64.20]}},
    {"type": "Feature", "properties": {"title": "Условная точка B"}, "geometry": {"type": "Point", "coordinates": [-18.86, 64.28]}},
    {"type": "Feature", "properties": {"title": "Учебный профиль A–B", "stroke": "#7156a0"}, "geometry": {"type": "LineString", "coordinates": [[-19.10, 64.20], [-19.02, 64.26], [-18.94, 64.24], [-18.86, 64.28]]}}
  ]
}
```

[Та же карта отдельным файлом](assets/native-lab/survey.geojson). Окно с properties по нажатию на объект зависит от интерфейса просмотрщика.

### 3. Две области с общей границей — TopoJSON

Это другая запись геометрии: соседние учебные полигоны ссылаются на общую дугу. Перемещать карту и менять масштаб можно так же; редактировать вершины в этом окне нельзя.

```topojson
{
  "type": "Topology",
  "objects": {
    "sheets": {"type": "GeometryCollection", "geometries": [
      {"type": "Polygon", "properties": {"title": "Западный лист", "fill": "#9469bd"}, "arcs": [[0, 1]]},
      {"type": "Polygon", "properties": {"title": "Восточный лист", "fill": "#38806e"}, "arcs": [[-1, 2]]}
    ]}
  },
  "arcs": [
    [[-19.0, 64.18], [-19.0, 64.30]],
    [[-19.0, 64.30], [-19.14, 64.30], [-19.14, 64.18], [-19.0, 64.18]],
    [[-19.0, 64.18], [-18.82, 64.18], [-18.82, 64.30], [-19.0, 64.30]]
  ]
}
```

[Те же области отдельным TopoJSON](assets/native-lab/sheets.topojson).

### 4. Схемы строит GitHub, а не экспортёр PNG

Ниже пять **живых блоков Mermaid**: схема выбора, последовательность, состояния, Git-граф и круговая диаграмма. Это отрисовка текста, не симулятор процесса. Кнопки панорамирования/масштаба зависят от текущего интерфейса GitHub; произвольные JavaScript-обработчики сюда не добавлены.

```mermaid
flowchart LR
    A[README] --> B{Что попробовать?}
    B --> C[Вращать STL]
    B --> D[Двигать карту]
    B --> E[Читать схему]
```

```mermaid
sequenceDiagram
    actor Reader as Читатель
    participant GH as GitHub
    participant File as Файл репозитория
    Reader->>GH: Открывает файл
    GH->>File: Читает поддерживаемый формат
    File-->>GH: Данные
    GH-->>Reader: Нативный просмотрщик
    Note over Reader,GH: Не запуск произвольного кода
```

```mermaid
stateDiagram-v2
    [*] --> Source
    Source --> Preview: открыть Preview
    Preview --> Source: открыть Code
    Preview --> Raw: открыть Raw
    Raw --> [*]
```

```mermaid
gitGraph
    commit id: "исходник"
    branch experiment
    checkout experiment
    commit id: "новый вид"
    checkout main
    merge experiment
    commit id: "готово"
```

```mermaid
pie showData
    title Три способа изучать этот стенд — условные доли
    "В README" : 5
    "В просмотрщике файла" : 4
    "В истории Git" : 2
```

[Исходная схема](assets/native-lab/flow.mmd) · [Последовательность](assets/native-lab/sequence.mmd) · [Состояния](assets/native-lab/states.mmd) · [Git-граф](assets/native-lab/git.mmd) · [Доли](assets/native-lab/pie.mmd). Числа в диаграмме долей учебные, не статистика посетителей.

### 5. Настоящее «до / после» со слайдером

**[Открыть сравнение двух версий PNG на GitHub](https://github.com/overbaffe1/gitEdit/commit/26c5431add793db98fa4207ae0be148d0166ecc0)** — выбери **Swipe**, затем **Onion Skin**, если эти режимы доступны в твоём интерфейсе. В первой версии круг оранжевый и полоски короче, во второй круг зелёный и полоски длиннее. Это один и тот же файл в двух коммитах, не картинка с нарисованным ползунком. **Откроется история изменений, не виджет внутри README.**

[Текущий PNG](assets/native-lab/revision.png) · [Код, создающий обе версии](atlas/samples/native_lab/diff_image.py). В мобильном интерфейсе набор средств сравнения может отличаться.

### 6. Ещё четыре просмотрщика — открой и попробуй

| Открыть на GitHub | Что делать | Где граница |
|---|---|---|
| [Каталог CSV](assets/native-lab/catalog.csv) · [тот же TSV](assets/native-lab/catalog.tsv) | Введи `map` или `3d` в поиск над таблицей, если он доступен; нажми номер строки для ссылки на неё | Поиск на странице файла, не в Markdown-таблице; набор элементов UI зависит от интерфейса GitHub |
| [Notebook с сохранённым результатом](assets/native-lab/mesh.ipynb) | Посмотри код и готовый текстовый вывод | GitHub не запускает Python, JS-виджеты и ячейки notebook |
| [PDF из существующей галереи](assets/pressroom/print-a4.pdf) | Открой документ в просмотрщике GitHub | PDF не встроен в README; ссылки внутри PDF GitHub может игнорировать |
| [Исходник Mermaid отдельным файлом](assets/native-lab/flow.mmd) | Сравни Preview и Code, если переключатель доступен | Это нативный рендер файла, не отдельное приложение |

### 7. Необычная разметка, которая действительно работает

Формулу ниже набирает GitHub, а не генератор картинки:

```math
V-E+F = 78-228+152 = 2
```

Это сумма характеристик двух компонент (тора и октаэдра), **не утверждение, что вся модель — одна сфера**.

<details open>
<summary>Нажми: это настоящий раскрывающийся блок, а не кнопка на картинке</summary>

Он открыт изначально, чтобы ничего не прятать. Сверни и разверни его мышью или клавиатурой. Выбор состояния не сохраняется в Git.

- [x] Отмеченный пункт списка.
- [ ] Неотмеченный пункт списка.

Эти галочки показывают состояние Markdown, а не форму для отправки ответов: в README не обещается изменение файла кликом.

Сноска делает переход к примечанию и обратно.[^native-lab-note]

</details>

[^native-lab-note]: Это обычная сноска GitHub Markdown. В длинном README примечание окажется внизу документа; GitHub добавляет обратную ссылку.

> [!IMPORTANT]
> Произвольный HTML/JS, iframe с сайтом, Three.js-сцена, запуск notebook и игра на canvas не становятся работающими виджетами от вставки в README. Не путай нативные просмотрщики со ссылками на Pages и анимациями-картинками.

[Полный реестр возможностей, пять типов alerts, адаптация по теме, видео и честные ограничения](atlas/native-lab.md) · [Постоянные ссылки на изученную документацию](atlas/samples/native_lab/sources.json). Все старые разделы ниже сохранены.

### 8. Автогруппировка точек и другие форматы документации

[Открыть карту с 800 учебными точками](assets/native-lab/clusters.geojson): отдаляй и приближай. GitHub документирует автоматическую кластеризацию больших наборов; появление групп зависит от масштаба и текущего просмотрщика. Точки созданы сеткой, не являются адресами людей или результатом наблюдений.

GitHub умеет показывать не только Markdown: [reStructuredText](assets/native-lab/notes.rst) · [AsciiDoc](assets/native-lab/notes.adoc) · [Org](assets/native-lab/notes.org). Это **другие разметки документа**, не три новых интерактивных движка. [Узнать версию Mermaid отдельным файлом](assets/native-lab/version.mmd).

<!-- native-lab:end -->

## Бюро странных вещей

<a href="atlas/foyer.md"><picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="assets/foyer/cover-dark-mobile.svg">
  <source media="(max-width: 640px)" srcset="assets/foyer/cover-light-mobile.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/foyer/cover-dark.svg">
  <img src="assets/foyer/cover-light.svg" width="1440" alt="Бюро странных вещей. Смотри. Собирай. Проверяй.">
</picture></a>

<a href="atlas/foyer-look.md"><picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="assets/foyer/look-dark-mobile.svg">
  <source media="(max-width: 640px)" srcset="assets/foyer/look-light-mobile.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/foyer/look-dark.svg">
  <img src="assets/foyer/look-light.svg" width="1440" alt="СМОТРЕТЬ. Свет врёт. Глаз достраивает.">
</picture></a>

<a href="atlas/foyer-make.md"><picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="assets/foyer/make-dark-mobile.svg">
  <source media="(max-width: 640px)" srcset="assets/foyer/make-light-mobile.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/foyer/make-dark.svg">
  <img src="assets/foyer/make-light.svg" width="1440" alt="СОБИРАТЬ. С экрана — на стол.">
</picture></a>

<a href="atlas/foyer-prove.md"><picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="assets/foyer/prove-dark-mobile.svg">
  <source media="(max-width: 640px)" srcset="assets/foyer/prove-light-mobile.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/foyer/prove-dark.svg">
  <img src="assets/foyer/prove-light.svg" width="1440" alt="ПРОВЕРЯТЬ. Красиво — ещё не значит верно.">
</picture></a>

**Три входа, без правильного порядка:** [смотреть](atlas/foyer-look.md) · [собирать](atlas/foyer-make.md) · [проверять](atlas/foyer-prove.md). Это короткие маршруты по уже существующим экспонатам, а не новая обязательная инструкция.

[Как устроено оформление и что подсмотрено в других README](atlas/foyer.md). Все старые экспонаты — дальше, без сокращений.

## Световой стол

Шесть диапозитивов из уже существующей галереи. **Нажми на изображение или подпись**, чтобы открыть экспонат: рамки декоративные, ссылки настоящие.

<table width="100%">
<tr>
<td width="50%" valign="top"><a href="atlas/printroom.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/lighttable/engraving-dark.png"><img src="assets/lighttable/engraving-light.png" width="100%" alt="01. Штриховая гравюра: статичная миниатюра, открыть разбор экспоната"></picture></a><br><a href="atlas/printroom.md"><strong>01 · Штриховая гравюра</strong></a><br><sub>Один рисунок. Другой язык печати.</sub></td>
<td width="50%" valign="top"><a href="atlas/afterlight.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/lighttable/rosette-dark.png"><img src="assets/lighttable/rosette-light.png" width="100%" alt="02. Гильоширные розетки: статичная миниатюра, открыть разбор экспоната"></picture></a><br><a href="atlas/afterlight.md"><strong>02 · Гильоширные розетки</strong></a><br><sub>Линия вместо готовой текстуры.</sub></td>
</tr>
<tr>
<td width="50%" valign="top"><a href="atlas/threadmoon.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/lighttable/moon-dark.png"><img src="assets/lighttable/moon-light.png" width="100%" alt="03. Нитяная луна: статичная миниатюра, открыть разбор экспоната"></picture></a><br><a href="atlas/threadmoon.md"><strong>03 · Нитяная луна</strong></a><br><sub>Изображение становится маршрутом.</sub></td>
<td width="50%" valign="top"><a href="atlas/stereogram.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/lighttable/depth-dark.png"><img src="assets/lighttable/depth-light.png" width="100%" alt="04. Скрытая глубина: статичная миниатюра, открыть разбор экспоната"></picture></a><br><a href="atlas/stereogram.md"><strong>04 · Скрытая глубина</strong></a><br><sub>Узор, в котором спрятан рельеф.</sub></td>
</tr>
<tr>
<td width="50%" valign="top"><a href="atlas/relief.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/lighttable/fold-dark.png"><img src="assets/lighttable/fold-light.png" width="100%" alt="05. Бумажный кристалл: статичная миниатюра, открыть разбор экспоната"></picture></a><br><a href="atlas/relief.md"><strong>05 · Бумажный кристалл</strong></a><br><sub>Из плоского листа — восемь граней.</sub></td>
<td width="50%" valign="top"><a href="atlas/rolling.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/lighttable/rolling-dark.png"><img src="assets/lighttable/rolling-light.png" width="100%" alt="06. Пара Туси: статичная миниатюра, открыть разбор экспоната"></picture></a><br><a href="atlas/rolling.md"><strong>06 · Пара Туси</strong></a><br><sub>Два круга рисуют прямую.</sub></td>
</tr>
</table>

[Контактный лист крупно](assets/lighttable/contact-sheet.jpg) · [Текстовый каталог и устройство оформления](atlas/lighttable.md). Миниатюры кадрированы для навигации: стереограмму и точные рисунки рассматривай в оригиналах.

## Ночной тираж

<a href="atlas/pressroom.md"><picture>
  <source media="(max-width: 640px) and (prefers-reduced-motion: reduce)" srcset="assets/pressroom/still-mobile.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/pressroom/still.svg">
  <source media="(max-width: 640px)" srcset="assets/pressroom/motion-mobile.svg">
  <img src="assets/pressroom/motion.svg" width="1440" alt="Ночной тираж: оранжевый месяц, синие линии и тёмная архитектура медленно совмещаются в один печатный плакат. Есть неподвижная версия.">
</picture></a>

Три цветовые формы медленно сходятся, затем рисунок надолго замирает. Это **графическая метафора приводки**, не симуляция печатного станка. Заголовок и подписи не двигаются.

[Неподвижный плакат PNG](assets/pressroom/still.png) · [Плакат A4 PDF](assets/pressroom/print-a4.pdf) · [Три слоя отдельно и устройство анимации](atlas/pressroom.md). При reduced-motion показывается статичная композиция; внутри SVG движение тоже отключается. Всё остальное в галерее сохранено.

## Материальная проба

<a href="atlas/materials.md"><picture>
  <source media="(max-width: 640px)" srcset="assets/materials/hero-mobile.jpg">
  <img src="assets/materials/hero.jpg" width="1440" alt="Одна объёмная форма с металлическими бликами на светлом студийном фоне. Собственная геометрия и CPU-рендер, не фотография.">
</picture></a>

<picture>
  <source media="(max-width: 640px)" srcset="assets/materials/comparison-mobile.jpg">
  <img src="assets/materials/comparison.jpg" width="1440" alt="Одна и та же сетка с одного ракурса: матовая фиолетовая стилизация, металлический блик и видимые рёбра. На телефоне варианты расположены вертикально.">
</picture>

**Одна геометрия, камера и видимость — три способа показать поверхность.** Это собственные иллюстративные шейдеры, не фотографии материалов и не физически точная модель отражения.

[Матовая крупно](assets/materials/matte.jpg) · [Металлический блик](assets/materials/metal.jpg) · [Рёбра крупно](assets/materials/wire.jpg) · [Модель STL](assets/materials/form.stl) · [Устройство и исследованные README](atlas/materials.md). В самом README — готовые статичные изображения: WebGL, GPU и внешние сервисы не требуются.

## Карта ночного бюро

<a href="atlas/wayfinding.md"><picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="assets/wayfinding/map-dark-mobile.svg">
  <source media="(max-width: 640px)" srcset="assets/wayfinding/map-light-mobile.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/wayfinding/map-dark.svg">
  <img src="assets/wayfinding/map-light.svg" width="1440" alt="Карта ночного бюро: три линии и девять остановок. Текстовые ссылки на все экспонаты — сразу под картой.">
</picture></a>

Это **схема просмотра, не географическая карта**. Цвет дублируется буквами A/B/C и номерами; станции внутри картинки не кнопки. Открывай экспонаты по ссылкам:

**A · Линия света:** [01 Гравюра](atlas/printroom.md) → [02 Розетки](atlas/afterlight.md) → [03 Нитяная луна](atlas/threadmoon.md).

**B · Линия объёма:** [04 Стереограмма](atlas/stereogram.md) → [05 Бумажный кристалл](atlas/relief.md) → [06 Материальная проба](atlas/materials.md).

**C · Линия движения:** [07 Пара Туси](atlas/rolling.md) → [08 Ночной тираж](atlas/pressroom.md) → [09 Код Грея](atlas/gray.md).

На телефоне линии становятся вертикальными; для тёмной темы есть отдельная палитра. [Крупная схема](assets/wayfinding/map-light.svg) · [Дизайн, текстовый маршрут и исследование](atlas/wayfinding.md).

## Гербарий синего часа

<a href="atlas/bluehour.md"><picture>
  <source media="(max-width: 640px)" srcset="assets/bluehour/hero-mobile.svg">
  <img src="assets/bluehour/hero.svg" width="1440" alt="Гербарий синего часа: светлая перистая ветвь на глубоком синем поле, бумажные поля и крупная музейная типографика. Собственный векторный рисунок, не фотография растения.">
</picture></a>

<a href="assets/bluehour/contact.svg"><picture>
  <source media="(max-width: 640px)" srcset="assets/bluehour/contact-mobile.svg">
  <img src="assets/bluehour/contact.svg" width="1440" alt="Три условных силуэта: 01 — перистая ветвь, 02 — веерный лист, 03 — зонтичное соцветие. На телефоне отпечатки расположены вертикально.">
</picture></a>

**Не растение, а ритм его силуэта.** Собственная геометрия, стилизованная под цианотипный отпечаток: без фотографии, химической симуляции и претензии на ботаническую точность. Синее поле одинаково в обеих темах — как лист бумаги, а не интерфейс.

[01 · Перистый ритм](assets/bluehour/fern.svg) · [02 · Веер света](assets/bluehour/fan.svg) · [03 · Созвездие зонтика](assets/bluehour/umbel.svg) · [Как нарисовано и какие README исследованы](atlas/bluehour.md). Векторные оригиналы можно открыть крупно; скрипты и внешние сервисы для просмотра не нужны.

## Бумажная сцена

<a href="atlas/paperstage.md"><picture>
  <source media="(max-width: 640px)" srcset="assets/paperstage/hero-mobile.svg">
  <img src="assets/paperstage/hero.svg" width="1440" alt="Бумажная сцена: пять цветных арочных рам, тёмный задник с оранжевым диском и лестница. Собственная векторная иллюстрация с условной глубиной, не фотография макета.">
</picture></a>

<picture>
  <source media="(max-width: 640px)" srcset="assets/paperstage/layers-mobile.svg">
  <img src="assets/paperstage/layers.svg" width="1440" alt="Сцена разобрана на шесть листов: пять одинаковых арочных рам разных цветов и сплошной задник. На телефоне — сетка из двух колонок и трёх рядов.">
</picture>

**Пять рам. Один просвет.** Глубина возникает из сдвига, цвета и перекрытий — без WebGL, фотографии и настоящей 3D-модели. Нижний рисунок показывает те же контуры отдельно: это разбор иллюстрации, **не выкройка для резки**.

[Сцена крупно](assets/paperstage/hero.svg) · [Разбор по слоям](assets/paperstage/layers.svg) · [Параметры сцены JSON](assets/paperstage/scene.json) · [Как нарисовано и какие README исследованы](atlas/paperstage.md). На телефоне — отдельные композиции; цвет бумаги одинаков в обеих темах.

## Тишина в линиях

<a href="atlas/contourpress.md"><picture>
  <source media="(max-width: 640px)" srcset="assets/contourpress/hero-mobile.svg">
  <img src="assets/contourpress/hero.svg" width="1440" alt="Тишина в линиях: тёмный топографический плакат со светло-зелёными контурами двух холмов и небольшой гряды. Собственная синтетическая поверхность, не реальные геоданные.">
</picture></a>

<picture>
  <source media="(max-width: 640px)" srcset="assets/contourpress/profile-mobile.svg">
  <img src="assets/contourpress/profile.svg" width="1440" alt="Разрез A — A′ вдоль y=0 той же сетки: линия проходит через два холма. Масштабы по горизонтали и вертикали различаются; высоты в условных единицах.">
</picture>

**Рельеф, которого нет на карте.** Восемнадцать уровней одного собственного поля; каждая третья линия толще. Пунктир A — A′ на плакате соответствует разрезу ниже. Это не местность, не результаты съёмки и не навигационная карта.

[Контуры крупно, без заголовка](assets/contourpress/contours.svg) · [Разрез CSV](assets/contourpress/profile.csv) · [Параметры и число контуров](assets/contourpress/audit.json) · [Алгоритм, оформление и исследованные README](atlas/contourpress.md). Для телефона подготовлены отдельные композиции; никакие картографические сервисы не вызываются.

## Один шаг — один изменённый бит

<p align="center"><a href="assets/gray/bench.zip"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/gray/proof.png">
  <img src="assets/gray/scan.gif" width="1000" alt="Переход позиции 31 в 32: обычный двоичный код меняет все шесть бит и при несогласованном чтении может показать 0. Код Грея меняет один бит и в модели старых/новых показаний оставляет только позиции 31 или 32.">
</picture></a></p>

Счётчик переходит **31 → 32**: `011111 → 100000`. Если шесть датчиков прочитают свои старые/новые биты не одновременно, можно получить **любое из 64 значений** — например, ноль. В отражённом **коде Грея** те же позиции записаны `010000 → 110000`: меняется только один бит, поэтому смесь даёт только **31 или 32**.

Проверены все **64 перехода кольца**, включая **63 → 0**, и все **4096 масок** старого/нового чтения. За полный оборот обычная запись меняет **126 бит**, код Грея — **64**. Это логические изменения, не измерение расхода энергии.

[Задерживать датчики и читать результат (офлайн ZIP)](assets/gray/bench.zip?raw=true) · [без движения](assets/gray/proof.png) · [диск A4](assets/gray/disk-a4.svg) · [сертификат всех переходов](assets/gray/certificate.json) · [проверка, границы и исследованные GitHub](atlas/gray.md).

Распакуй ZIP и открой `gray.html`: выбирай переход и старое/новое значение каждой дорожки. Гарантия относится **только к одному соседнему переходу и устойчивым старым/новым битам**. Это не код исправления ошибок: произвольная порча одного бита может превратить позицию 0 в 31. Печатный диск — учебная схема, не откалиброванный датчик. Сеть не нужна.

## Двенадцать монет — три взвешивания

<p align="center"><a href="assets/coins/bench.zip"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/coins/proof.png">
  <img src="assets/coins/weigh.gif" width="1000" alt="Три взвешивания по четыре монеты против четырёх различают все 24 случая: каждая из двенадцати монет может быть тяжелее или легче. Показания постепенно оставляют единственную гипотезу.">
</picture></a></p>

Одна из **12 монет** отличается массой. Неизвестно, какая и в какую сторону. Три заранее заданных взвешивания — каждый раз **четыре против четырёх** — определяют и номер, и ответ **«тяжелее / легче»**. Все **24 случая** проверены отдельным сложением масс на чашах.

А **13 монет** уже нельзя: хотя **26 гипотез помещаются в 27 троек исходов**, первое взвешивание не даёт нужного разбиения. Чтобы ветка наклона поместилась в два оставшихся взвешивания, нужно **не больше четырёх монет на чаше**; чтобы поместилась ветка равновесия — **не меньше пяти**. Не поможет даже адаптивный план.

[Взвешивать и вводить свои показания (офлайн ZIP)](assets/coins/bench.zip?raw=true) · [без движения](assets/coins/proof.png) · [план и ответы A4](assets/coins/plan-a4.svg) · [план JSON](assets/coins/plan.json) · [24 случая CSV](assets/coins/cases.csv) · [доказательство, ограничения и исследованные GitHub](atlas/coins.md).

Распакуй ZIP и открой `coins.html`: выбери учебный случай или отдельно введи три результата настоящих весов. Условия существенны: **ровно одна** отличающаяся монета, идеальные чашечные весы, одинаковое число монет на чашах, без внешнего эталона. Бумажные подписи не заменяют разные массы. Сеть не нужна.

## Лучше в каждой группе — хуже в сумме

<p align="center"><a href="assets/simpson/bench.zip"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/simpson/proof.png">
  <img src="assets/simpson/mix.gif" width="1000" alt="Метод A выше B по доле успехов и на простых, и на сложных задачах. При разном составе групп общий результат меняется: A получает 36 процентов против 74 у B. При одинаковых весах A снова выше.">
</picture></a></p>

A решает **90 % против 80 %** простых задач и **30 % против 20 %** сложных. Но общий результат — **36 % против 74 %**, уже в пользу B. Никакой ошибки в сложении: A получил 90 сложных задач, B — только 10.

Это **парадокс Симпсона** на вымышленных данных. Меняй состав выборок, не меняя групповые доли: из **81 состава** в **28** общий порядок переворачивается. При одинаковых весах групп A всегда впереди на **10 процентных пунктов**.

[Менять состав и общие веса (офлайн ZIP)](assets/simpson/bench.zip?raw=true) · [без движения](assets/simpson/proof.png) · [карта 81 состава](assets/simpson/grid.svg) · [объяснение A4](assets/simpson/mix-a4.svg) · [точное свидетельство](assets/simpson/reversal.json) · [арифметика, ограничения и исследованные GitHub](atlas/simpson.md).

Распакуй ZIP и открой `simpson.html`: две ручки задают составы, третья — одинаковые веса для сравнения. Все **891 пары стандартизованных долей** проверены точными дробями. Это не новые наблюдения и **не доказательство причинного превосходства**: ни общей, ни групповой таблицы самой по себе для такого вывода недостаточно. Сеть не нужна.

## Семь лампочек находят сломанную

<p align="center"><a href="assets/hamming/bench.zip"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/hamming/proof.png">
  <img src="assets/hamming/checks.gif" width="1000" alt="Семь бит и три группы чётности. При одной ошибке двоичный синдром указывает её позицию; при двух ошибках слепое исправление создаёт другое допустимое слово.">
</picture></a></p>

Сломай одну лампочку — три проверки чётности назовут её номер. Например, **S4 S2 S1 = 101₂ = 5**: нужно изменить пятый бит. Код Хэмминга **(7,4)** добавляет к четырём битам данных три контрольных и исправляет любую одиночную ошибку.

А теперь измени **два бита: 3 и 5**. Синдром покажет **6**. Декодер послушно «исправит» шестой бит, все проверки пройдут — но сообщение станет **неправильным**. Допустимое кодовое слово ещё не доказывает, что восстановлено отправленное.

[Переключать биты и видеть проверки (офлайн ZIP)](assets/hamming/bench.zip?raw=true) · [без движения](assets/hamming/proof.png) · [памятка A4](assets/hamming/parity-a4.svg) · [свидетельство одной ошибки](assets/hamming/single.json) · [контрпример с двумя](assets/hamming/double.json) · [доказательство, полный аудит и исследованные GitHub](atlas/hamming.md).

Распакуй ZIP и открой `hamming.html`. Проверены все **2048 передач**: 16 сообщений × 128 масок повреждения. Все **112 одиночных ошибок** исправлены; все **336 двойных** обнаруживаются ненулевым синдромом, но слепое исправление даёт неверный результат. Гарантия — **не более одной ошибки**; это обычный (7,4), не расширенный (8,4) SECDED. Сеть не нужна.

## 32 лампочки хранят все 32 слова

<p align="center"><a href="assets/necklace/bench.zip"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/necklace/proof.png">
  <img src="assets/necklace/scan.gif" width="1000" alt="Окно из пяти бит движется по кольцу из 32 лампочек. Каждое слово от 00000 до 11111 встречается ровно один раз, включая окна через шов кольца.">
</picture></a></p>

Выбери любое слово из пяти нулей и единиц. На этом кольце оно найдётся **ровно в одном месте**. Все **32 слова** помещаются в **32 битах**, потому что соседние окна используют общие четыре бита. Это цикл де Брёйна, а не сжатие произвольных сообщений.

Короче нельзя: у кольца из 32 клеток только 32 начала окна. А если разрезать кольцо, потребуются **36 бит** — первые четыре нужно повторить за швом, иначе потеряются четыре слова.

[Двигать окно и находить слова (офлайн ZIP)](assets/necklace/bench.zip?raw=true) · [без движения](assets/necklace/proof.png) · [бумажное кольцо A4](assets/necklace/loop-a4.svg) · [лента JSON](assets/necklace/certificate.json) · [все позиции слов](assets/necklace/words.csv) · [построение, проверка и исследованные GitHub](atlas/necklace.md).

Распакуй ZIP и открой `necklace.html`: можно выбрать слово, пройти через шов или испортить бит в отдельной копии и проверить, какие слова пропали. Либо собери бумажную ленту из четырёх полосок. Сеть не нужна. Направление чтения и границы бит считаются известными; это **не шифр и не исправляющий ошибки код**.

## Две дырки — и мозаика невозможна

<p align="center"><a href="assets/domino/bench.zip"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/domino/proof.png">
  <img src="assets/domino/tiling.gif" width="1000" alt="Слева 31 домино покрывает доску с двумя дырками разных цветов. Справа удалены два тёмных угла: остаётся 30 тёмных и 32 светлых клетки, поэтому покрытие невозможно.">
</picture></a></p>

Сдвинули одну дырку на соседнюю клетку — и вместо готового покрытия получили **доказуемую невозможность**. Каждое домино закрывает одну тёмную и одну светлую клетку. Когда осталось **30 / 32**, никакая перестановка 31 домино не поможет.

А если дырки разных цветов? Один замкнутый маршрут по всем 64 клеткам даёт покрытие **для любой такой пары**: разрежь его дырками, получи две чётные цепочки и объедини соседние клетки попарно. Проверены все **2016 пар**: **1024** допускают покрытие, **992** запрещены цветовым дисбалансом. Отдельный алгоритм паросочетания подтвердил каждый ответ.

[Выбрать две дырки и увидеть покрытие (офлайн ZIP)](assets/domino/bench.zip?raw=true) · [сравнение без движения](assets/domino/proof.png) · [доска A4](assets/domino/board-a4.svg) · [31 домино для вырезания](assets/domino/pieces-a4.svg) · [покрытие JSON](assets/domino/possible.json) · [доказательство, проверка и исследованные GitHub](atlas/domino.md).

Распакуй ZIP и открой `domino.html`: выбирай клетки, показывай маршрут и проверяй все пары без сети. Или распечатай оба листа A4 в **100 %** и попробуй руками. Утверждение о достаточности разных цветов относится **только к двум дыркам полной доски 8×8**, а не к любой вырезанной фигуре.

## Два вентиля, один предел

<p align="center"><a href="assets/flow/bench.zip"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/flow/proof.png">
  <img src="assets/flow/valves.gif" width="1000" alt="Сеть с двумя регулируемыми трубами. Исходный максимум 12; расширение любого одного вентиля ничего не меняет, обоих — даёт 14. Красные рёбра показывают разрез, доказывающий предел.">
</picture></a></p>

Расширили вход — поток остался **12**. Расширили только выход — снова **12**. Расширили оба — получили **14**. Дальше эти два вентиля уже не помогут: другое узкое место пропускает не больше **5 + 3 + 6 = 14**.

Ответ здесь состоит из двух частей: допустимый поток показывает, сколько **можно**, а разрез сети — почему **больше нельзя**. Границы совпали — максимум доказан без доверия к решателю. Для всех **169** положений регуляторов дополнительно перебраны **10 816 разрезов**.

[Покрутить вентили и выбрать свой разрез (офлайн ZIP)](assets/flow/bench.zip?raw=true) · [сеть без движения](assets/flow/proof.png) · [карта всех положений](assets/flow/map.svg) · [свидетельство для потока 14](assets/flow/both.json) · [проверка, модель и исследованные GitHub](atlas/flow.md).

Распакуй ZIP и открой `flow.html`: можно исследовать любой из 64 разрезов или испортить поток и увидеть отказ проверки. Это управляемый поток с ограничениями ёмкости, не расчёт давления и не симуляция жидкости. Сеть стенду не нужна.

## Лампочки с двумя невидимыми печатями

<p align="center"><a href="assets/lights/bench.zip"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/lights/proof.png">
  <img src="assets/lights/switches.gif" width="920" alt="Слева поле Lights Out гаснет за девять нажатий. Справа изменена одна угловая лампа, и поле стало нерешаемым. Два узора внизу показывают сохраняемые чётности.">
</picture></a></p>

Нажатие меняет крест из лампочек. Исходное поле можно погасить, нажав **все 25 кнопок**, но точный минимум — **9**. Измени только одну угловую лампу — и теперь погасить поле невозможно вообще.

Две «печати» считают чётность света под своими узорами. Любой разрешённый ход сохраняет обе. У погашенного поля — **0 / 0**, у невозможного двойника — **0 / 1**. Ранг матрицы **23 из 25** объясняет и запрет, и то, почему решаема ровно **четверть всех полей**.

[Играть, редактировать и выбирать решения (офлайн ZIP)](assets/lights/bench.zip?raw=true) · [сравнение без движения](assets/lights/proof.png) · [оба узора крупно](assets/lights/seals.svg) · [матричный сертификат](assets/lights/certificate.json) · [доказательство и исследованные GitHub](atlas/lights.md).

Распакуй ZIP и открой `lights.html`: у решаемого поля ровно четыре маски нажатий. У нашего — на **9, 13, 13 и 25** кнопок. Независимый проверяющий воспроизводит **202 обратимые операции строк** и проверяет весь набор решений. Сеть не нужна; редактор одиночных ламп явно отделён от игровых ходов.

## Два устойчивых ответа

<p align="center"><a href="assets/matching/bench.zip"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/matching/proof.png">
  <img src="assets/matching/proposals.gif" width="920" alt="Одни и те же предпочтения восьми участников с каждой стороны. Когда предлагает A или B, получаются два устойчивых назначения, различающихся семью парами.">
</picture></a></p>

Предпочтения не поменялись. Поменялась только сторона, которая делает предложения, — и **семь из восьми пар стали другими**. Оба ответа устойчивы: нет двух участников, которым обоим выгоднее выбрать друг друга вместо текущих партнёров.

Здесь перебраны **все 40 320 назначений**. Устойчивых ровно **пять**; каждый участник предлагающей стороны получает лучшего для себя партнёра **среди устойчивых вариантов**. Это не обещание первого места всем и не гарантия справедливости.

[Пройти предложения и обменять партнёров (офлайн ZIP)](assets/matching/bench.zip?raw=true) · [два ответа без движения](assets/matching/proof.png) · [все предпочтения](assets/matching/problem.json) · [полный сертификат](assets/matching/certificate.json) · [проверка, ограничения и исследованные GitHub](atlas/matching.md).

Распакуй ZIP, открой `matching.html`: можно пройти процесс по шагам, вручную обменять две пары и увидеть, кто теперь предпочитает друг друга. Стенд проверяет все **64 сочетания**, объясняет блокирующую пару и умеет полностью повторить перебор. Сеть не нужна.

## Лишняя дорога делает путь дольше

<p align="center"><a href="assets/braess/bench.zip"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/braess/proof.png">
  <img src="assets/braess/roads.gif" width="920" alt="Слева две дороги дают равновесное время 65 минут. Справа добавлена бесплатная перемычка — и равновесная поездка занимает уже 80 минут.">
</picture></a></p>

Добавили бесплатную перемычку — получили **80 минут вместо 65**. Все выбирают кратчайший маршрут при сложившихся потоках, но новое равновесие хуже старого. Это парадокс Браесса: индивидуально разумный выбор не обязан давать лучший общий результат.

Здесь не случайная симуляция: потоки вычислены **точными дробями**, отдельный проверяющий заново собирает нагрузки рёбер и проверяет все доступные пути. При спросе 4000 новый путь стоит 80 минут, а старые альтернативы — по 85.

[Открыть перемычку и изменить спрос (офлайн ZIP)](assets/braess/bench.zip?raw=true) · [сети без движения](assets/braess/proof.png) · [график: когда дорога вредит](assets/braess/demand.svg) · [модель, проверка и исследованные GitHub](atlas/braess.md).

Распакуй ZIP, открой `roads.html` и подвигай спрос: ухудшение возникает только при **3000 < Q < 9000**. Это стационарная модель непрерывного потока, не прогноз для города; движущиеся точки — схема, не микросимуляция машин. Сеть стенду не нужна.

## Один обмен — и выхода нет

<p align="center"><a href="assets/puzzle/bench.zip"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/puzzle/proof.png">
  <img src="assets/puzzle/route.gif" width="920" alt="Слева восьмёрка на поле 3 на 3 решается за 31 ход. Справа те же фишки с обменёнными 1 и 2: до цели не добраться ни за какое число ходов.">
</picture></a></p>

Слева — **31 ход до дома**. Справа поменяли местами только 1 и 2 — и дом стал недостижим. Никакое терпение не поможет: каждый разрешённый сдвиг сохраняет чётность инверсий, а обмен двух фишек её меняет.

Это «восьмёрка», маленький родственник пятнашек. Для неё здесь рассчитаны **все 362 880 перестановок**: половина достижима, половина — нет. Число оставшихся ходов в стенде **точное**. Независимый проверяющий подтверждает его на всех **483 840 направленных переходах** достижимой части.

[Поиграть и обменять две фишки (офлайн ZIP)](assets/puzzle/bench.zip?raw=true) · [оба поля без движения](assets/puzzle/proof.png) · [сколько позиций на каждом расстоянии](assets/puzzle/histogram.svg) · [проверка и доказательство](atlas/puzzle.md).

Распакуй ZIP и открой `puzzle.html`: можно ввести свою раскладку и запросить оптимальный ход. Сеть не нужна. Цель фиксирована: **123 / 456 / 780**; для полного поля 4×4 эта таблица не подходит.

## Кости без чемпиона

<p align="center"><a href="assets/dice/table.zip"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/dice/proof.png">
  <img src="assets/dice/cycle.gif" width="920" alt="Четыре кости Эфрона побеждают друг друга по кругу. У каждой стрелки ровно 24 победы из 36, справа раскрывается полная сетка исходов.">
</picture></a></p>

Выбирай любую кость — найдётся другая, которая победит её с вероятностью **2/3**. Но и её можно побить: **A → B → C → D → A**. Это честные шестигранные кости с необычными числами, а не подстроенные броски.

Вместо тысячи случайных попыток — **все 36 исходов каждой пары**. А теперь измени правило: сравни суммы **двух** независимых бросков. Две стрелки развернутся, две останутся; преимущество второго выбора перестанет быть гарантированным.

[Выбрать кость и сменить правило (офлайн ZIP)](assets/dice/table.zip?raw=true) · [развёртки четырёх костей на A4](assets/dice/nets-a4.svg) · [неподвижный кадр](assets/dice/proof.png) · [точный аудит](assets/dice/audit.json) · [математика, проверка и исследованные GitHub](atlas/dice.md).

Распакуй ZIP, открой `table.html`: таблицы и каждый из 36 или 1296 исходов считаются без сети. Независимый Python-проверяющий перебирает **21 312 исходов**. Вероятность — не гарантия выигрыша; бумажные развёртки — учебная модель, а не откалиброванный генератор случайности.

## Переселение картинки с доказательством

<p align="center"><a href="assets/transport/bench.zip"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/transport/proof.png">
  <img src="assets/transport/migration.gif" width="840" alt="64 частицы спирали переселяются в звезду. Слева — ближайшая свободная цель, справа — глобальное назначение с проверяемым доказательством оптимальности.">
</picture></a></p>

Одна спираль, одна звезда, **64 частицы**. Слева каждая хватает ближайшую свободную цель. Справа назначения согласованы глобально: **47 854 вместо 62 850** — жадный вариант на 31,34 % дороже по сумме квадратов расстояний.

Это не только красивая траектория: к ответу приложены целые потенциалы. Независимый проверяющий проверяет **4096 неравенств** и получает ту же нижнюю границу **47 854**. Лучше уже нельзя — для этой задачи и этой цены.

[Подвигать время и испортить доказательство (офлайн ZIP)](assets/transport/bench.zip?raw=true) · [неподвижный кадр](assets/transport/proof.png) · [задача](assets/transport/problem.json) · [сертификат](assets/transport/certificate.json) · [проверка, математика и исследованные репозитории](atlas/transport.md).

Распакуй ZIP и открой `transport.html`: сеть не нужна. Движение — иллюстрация назначения, не обещание отсутствия столкновений; оптимизируется сумма **квадратов**, а не сумма длин. Всё, что было в галерее раньше, осталось ниже.

## Зеркальный конёк

<p align="center"><a href="assets/catoptric/sheet-a4.pdf"><picture>
  <source media="(max-width: 540px)" srcset="assets/catoptric/mirror.png">
  <img src="assets/catoptric/proof.png" width="840" alt="На бумаге — распластанный веер с завитком у выемки. В расчётном отражении цилиндра из этих чернил собирается морской конёк. Открыть печатный лист A4.">
</picture></a></p>

На листе медная отметка вытянута в овал. В цилиндрическом зеркале она становится круглой, хвост сворачивается спиралью, а надпись **HIPPOCAMPUS** снова читается слева направо. Это зеркальная анаморфоза: вид в зеркале рассчитан по готовому отпечатку, а не по картинке конька.

[Лист A4 для печати (PDF)](assets/catoptric/sheet-a4.pdf?raw=true) · [оба вида рядом (PNG)](assets/catoptric/proof.png) · [проследить луч без настоящего зеркала (ZIP)](assets/catoptric/bench.zip?raw=true).

На столе: печатай в масштабе **100 %** и поставь на круг гладкий зеркальный цилиндр **Ø 50 мм** высотой от 80 мм. Глаз — со стороны стрелки, в 28 см от оси по столу и в 24 см над листом. Без печати: распакуй ZIP, открой `mirror.html` и коснись глаза конька — второй прицел найдёт его на бумаге.

## Одна форма, три тени

<p align="center"><a href="assets/shadow-type/git.stl"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/shadow-type/proof.png">
  <img src="assets/shadow-type/git.gif" width="672" alt="Одна объёмная литера поворачивается. Её силуэт спереди — G, сбоку — I, сверху — T. Открыть модель STL.">
</picture></a></p>

Спереди видна **G**. Четверть оборота — и на её месте **I**. Сверху читается **T**. Меняется только ракурс: во всех трёх случаях это те же 114 кубиков.

[Повернуть фигуру самому (STL)](assets/shadow-type/git.stl) · [три проекции без движения (PNG)](assets/shadow-type/proof.png).

## Медуза, записанная звуком

<p align="center"><a href="assets/aurelia/swim.gif"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/aurelia/trace.png">
  <img src="assets/aurelia/swim.gif" width="704" alt="На экране медуза сжимает и расправляет купол. Рядом — две звуковые дорожки; метки на них задают положение светлой точки на контуре.">
</picture></a></p>

В `aurelia.wav` нет ни одного видеокадра. Высота оранжевой дорожки в отмеченной точке задаёт **X**, высота сиреневой в тот же момент — **Y**. За 800 таких пар луч обводит медузу целиком. Этот GIF построен из готового WAV.

[Забрать стерео-WAV (4 секунды)](assets/aurelia/aurelia.wav?raw=true) · [карманный осциллограф (ZIP)](assets/aurelia/scope.zip?raw=true) · [кадр без движения (PNG)](assets/aurelia/trace.png).

Распакуй ZIP, открой `aurelia.html` и переключи **«Стерео» → «Моно»**. Медуза сложится в диагональ: на обе оси теперь идёт одно и то же значение. Это видно даже на паузе; сеть и звук не нужны.

## Сумеречный лист

<p align="center"><a href="assets/twilight/proof.png"><img src="assets/twilight/glass.png" width="360" alt="На белом фоне из прозрачного листа проступает лисица, на тёмном — сипуха. Медные риски у глаз остаются на месте. Нажми, чтобы сравнить оба оттиска."></a></p>

Кто смотрит на тебя с листа? На белой странице — **лисица**, на тёмной — **сипуха**. Посмотри на зрачки: у обоих они на одной высоте. Это один прозрачный PNG, а не две картинки, которые README подбирает по теме.

<details open>
<summary>Подложить оба фона рядом, не меняя тему</summary>

<a href="assets/twilight/proof.png"><img src="assets/twilight/proof.png" width="720" alt="Один и тот же PNG на двух подложках: слева лисица на белой бумаге с солнцем, справа сипуха на графитовой с месяцем."></a>

Если просмотрщик обозначает прозрачность серой «шахматкой», на ней могут проступить оба рисунка.

</details>

[Забрать прозрачный лист](assets/twilight/glass.png?raw=true) · [световой стол с ползунком (ZIP)](assets/twilight/table.zip?raw=true). Распакуй архив и открой `table.html`: границу белой бумаги можно провести прямо между глазами.

## Шрифт-кладовщик

<p align="center"><a href="assets/typecase/delivery.gif"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/typecase/proof.png">
  <img src="assets/typecase/delivery.gif" width="720" alt="Наборный склад. Цифра 6 толкает ящик к правой стене, Backspace возвращает его, и робот обходит ящик, чтобы доставить его на ромб. Справа видна набранная строка.">
</picture></a></p>

`0866` — ящик застрял у правой стены. Сотри последнюю шестёрку: получится `086`, и ящик отойдёт на клетку назад. **Это одно текстовое поле.** В шрифте *Typecase Dock* каждому положению робота и ящика соответствует свой знак. Кадры GIF отпечатаны этим шрифтом; сыграть можно в офлайн-пробнике.

[Сыграть без установки шрифта (ZIP)](assets/typecase/typecase.zip?raw=true) · [забрать сам TTF](assets/typecase/dock.ttf?raw=true) · [два оттиска до и после Backspace](assets/typecase/proof.png).

Распакуй ZIP и открой `dock.html`. Доведи ящик с крестом до ромба: **8** ↑, **4** ←, **2** ↓, **6** →. Поставь галочку «Снять шрифт» — вместо комнаты увидишь свой маршрут цифрами.

## Бумажный кристалл

**Кристалл в 3D:** [студия «Грань» — текстуры и движение](https://rawcdn.githack.com/overbaffe1/gitEdit/7b8b2cb05c77223867c772de0d411330f1eddc9f/docs/index.html) · [синий просмотрщик GitHub — отдельный STL](assets/crystal.stl).

<p align="center"><a href="assets/night-shift/fold.gif"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/night-shift/fold-still.png">
  <img src="assets/night-shift/fold.gif" width="620" alt="Восемь граней кристалла разворачиваются в один лист и собираются обратно. Нажми, чтобы открыть GIF целиком.">
</picture></a></p>

**01 / Форма.** У кристалла разрезали пять рёбер. Остальные семь работают как сгибы: зелёные грани расходятся веером, абрикосовые ложатся вдоль края. Проследи за штрихами на любой грани — бумага поворачивается, но не растягивается.

<details open>
<summary><b>Разложить выкройку на столе</b></summary>

<a href="assets/night-shift/crystal-net.svg"><img src="assets/night-shift/crystal-net.svg" width="620" alt="Выкройка из восьми треугольников. Пунктир — сгибы, буквы A–E попарно отмечают швы; на одном краю каждой пары есть клапан."></a>

Это раскрой именно этой модели. Режь по сплошным линиям, сгибай по пунктиру; **A** соединяется с **A**, **B** с **B** и так далее. Внизу листа — линейка 30 мм для проверки масштаба при печати.

</details>

<a href="assets/night-shift/weeks-tape.svg"><img src="assets/night-shift/ticket-fold.svg" width="300" alt="Билет 1 из 3 — открыть файл перфоленты"></a>

### Покрути кристалл

<p><a href="https://rawcdn.githack.com/overbaffe1/gitEdit/7b8b2cb05c77223867c772de0d411330f1eddc9f/docs/index.html"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="docs/poster.jpg">
  <img src="assets/crystal-theatre.gif" width="704" alt="Восемь малахитовых створок расходятся, открывая янтарное ядро и две латунные орбиты, и снова смыкаются. Нажми, чтобы управлять моделью в студии.">
</picture></a></p>

**Малахитовая капсула.** Прожилки нанесены на те же восемь граней бумажного кристалла. За один оборот можно увидеть и камень снаружи, и гравировку на обратной стороне створок. Здесь идёт восьмисекундная кинопетля — раскрывать картинки не нужно.

**[Открыть 3D-студию «Грань» →](https://rawcdn.githack.com/overbaffe1/gitEdit/7b8b2cb05c77223867c772de0d411330f1eddc9f/docs/index.html)** · **[Включить парусник из MyWorkAiBrain →](https://rawcdn.githack.com/overbaffe1/gitEdit/7b8b2cb05c77223867c772de0d411330f1eddc9f/docs/index.html?scene=ship)**

Без текстур и клипа: **[открыть тот же кристалл в синем просмотрщике GitHub (STL)](assets/crystal.stl)**.

При первом открытии студии CDN может попросить подтвердить переход к странице `gitEdit`. В студии можно потянуть модель мышью или пальцем, остановить клип и передвинуть ползунок времени. У парусника проигрывается его собственная анимация парусов, волн и чайки. Можно открыть свой GLB или STL; для STL — добавить рисунок на поверхность. [Та же студия для работы без сети (ZIP)](https://github.com/overbaffe1/gitEdit/raw/refs/heads/main/assets/crystal-view.zip): распакуй и открой `crystal.html`. Паруснику при первом открытии нужен интернет или скачанный `ship.glb`.

### Кейс проекта

**Один кристалл, два прохода.** Слева — рёбра на чертёжной сетке, справа — те же грани под цветным светом. Граница сама проходит по рисунку. Верхушка не смещается: положение камеры в обоих кадрах одинаковое.

<p><a href="assets/crystal-wipe.gif"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/crystal-wipe.png">
  <img src="assets/crystal-wipe.gif" width="576" alt="Один ракурс кристалла: слева каркас на бумаге, справа цветные грани. Граница сравнения движется сама.">
</picture></a></p>

<details open>
<summary>Положить оба кадра рядом и рассмотреть без движения</summary>

<a href="assets/crystal-wire.png"><img src="assets/crystal-wire.png" width="315" alt="Каркас кристалла с видимыми и скрытыми рёбрами"></a> <a href="assets/crystal-light.png"><img src="assets/crystal-light.png" width="315" alt="Тот же ракурс с цветом граней и полосами отражённого света"></a>

</details>

**Оттиск для терминала.** Тот же вид умещается в 20 столбцов текста. Светлые и тёмные знаки заменяют краску; этот кристалл останется виден даже без загрузки картинок.

<pre>
           ▒
          ▒▓▓
         ▒▒▓▓▓
        ▒▒▒▓▓▓
       ▒▒▒▓▓▓▓▓
     ▒▒▒▒▒▓▓▓▓▓▓
    ▒▒▒▒▒▒▓▓▓▓▓▓▓
   ▒▒▒▒▒▒▓▓▓▓▓▓▓▓
  ▒▒▒▒▒▒▒▓▓▓▓▓▓▓▓▓
 ▒▒▒▒▒▒▒▒▓▓▓▓▓▓▓▓▓▓
░▒▒▒▒▒▒▒▓▓▓▓▓▓▓▓▓▓▓▓
  ░░░░▒▒▓▓▓▓▓▓░░░░░
   ░░░░░░░░░░░░░░
     ░░░░░░░░░░
       ░░░░░
        ░░
</pre>

## Перфолента

<p align="center"><a href="assets/night-shift/weeks-tape.svg"><picture>
  <source media="(max-width: 600px)" srcset="assets/night-shift/weeks-tape-compact.svg">
  <img src="assets/night-shift/weeks-tape.svg" width="638" alt="Перфолента на 16 недель. В колонках 07 и 15 пробиты 32, 8 и 4; в пятнадцатой есть ещё нижнее отверстие.">
</picture></a></p>

**02 / Данные.** У каждой недели свой столбец. Тёмный круг — пробитое отверстие: сложи веса напротив таких кругов. Ряд маленьких точек нужен для подачи ленты и в сумму не входит.

Это **398 коммитов LazyGit** за 6 января — 27 апреля 2025 года, не активность автора профиля. Издалека две выделенные недели почти одинаковы. **Чем № 15 отличается от № 07?**

<details open>
<summary><b>Положить колонки рядом и прочитать код</b></summary>

<a href="assets/night-shift/weeks-key.svg"><img src="assets/night-shift/weeks-key.svg" width="476" alt="Расшифровка: 32 + 8 + 4 = 44; 32 + 8 + 4 + 1 = 45."></a>

**Одним отверстием в дорожке 1.** 17–23 февраля — 44 коммита, 14–20 апреля — 45. Те же шестнадцать недель превратились в [календарь](assets/snake-weeks.gif) и [квартал](assets/weekly-skyline.stl).

</details>

<a href="assets/night-shift/moth-projector.svg"><img src="assets/night-shift/ticket-tape.svg" width="300" alt="Билет 2 из 3 — открыть файл проектора"></a>

### Приёмы из других README

#### Город вкладов

<p><a href="assets/contribution-city.gif"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/contribution-city.png">
  <img src="assets/contribution-city.gif" width="680" alt="Ночной город вкладов: синие башни растут на календарной сетке, рядом видны доли языков и виды вкладов.">
</picture></a></p>

Башни растут прямо здесь. Первый кадр показывает **весь город**, а движение повторяется, так что его не пропустишь при прокрутке. В режиме уменьшенного движения останется тот же ночной вид. Это календарь из демонстрации **yoshi389111** за 2021–2022 годы, не статистика этого профиля. Это иллюстрация, а не вращаемая сцена. Для вращения есть [отдельный STL квартала](assets/weekly-skyline.stl).

#### Змейка на календаре

<p><a href="assets/snake-weeks.gif"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/snake-weeks.png">
  <img src="assets/snake-weeks.gif" width="552" alt="Змейка проходит по 112 клеткам календаря LazyGit. За 16 недель в снимке 398 коммитов.">
</picture></a></p>

Один столбец — неделя, верхняя клетка — понедельник. Змейка гасит клетки по пути; чем светлее нетронутая клетка, тем больше в тот день было коммитов. Это наш рисунок по истории **LazyGit**: 398 коммитов за 16 недель, с 6 января по 27 апреля 2025 года. Ни бот, ни вход в аккаунт для просмотра не нужны.

#### Квартал в 3D

Каждый дом — одна неделя из календаря LazyGit, единица высоты — один коммит. На рисунке тот же квартал, что и в STL. Найди самый высокий дом и сравни его с соседями.

<p><a href="assets/weekly-skyline.stl"><img src="assets/weekly-skyline.svg" width="560" alt="16 домов разной высоты. Открыть квартал отдельным STL в просмотрщике GitHub."></a></p>

[Повернуть квартал на GitHub (STL)](assets/weekly-skyline.stl) · [открыть рисунок (SVG)](assets/weekly-skyline.svg)

<details open>
<summary>Какая неделя оказалась самой высокой?</summary>

**7–13 апреля: 59 коммитов.** Следующая неделя дала 45. В анимации клетки показывают отдельные дни, а в квартале хорошо видна сумма за неделю.

</details>

## Театр теней

<p align="center"><a href="assets/night-shift/moth-projector.svg"><picture>
  <source media="(max-width: 600px) and (prefers-reduced-motion: no-preference)" srcset="assets/night-shift/moth-projector-compact.svg">
  <source media="(max-width: 600px)" srcset="assets/night-shift/moth-still-compact.svg">
  <source media="(prefers-reduced-motion: no-preference)" srcset="assets/night-shift/moth-projector.svg">
  <img src="assets/night-shift/moth-still.svg" width="636" alt="Оптический театр. В первом окне крылья видны сквозь прорези решётки, во втором — та же поза без полос.">
</picture></a></p>

**03 / Движение.** В первом окне мотылёк машет крыльями, хотя рисунок под решёткой неподвижен. Сдвинулась решётка — в просвет попали полоски следующей позы. Во втором окне для сравнения та же фаза целиком.

Одна позиция держится 1,4 секунды. Здесь решётка перемещается сама, не за курсором; при уменьшении движения остаётся неподвижная пара окон.

<details open>
<summary><b>Снять решётку и достать четыре кадра</b></summary>

**Так выглядит бумага без решётки.** На ней уже напечатаны все четыре положения крыльев вперемешку.

<a href="assets/night-shift/moth-paper.svg"><img src="assets/night-shift/moth-paper.svg" width="360" alt="На неподвижном листе наложены широкие и узкие силуэты мотылька, каждый составлен только из своих тонких полос."></a>

**А это исходные позы.** Первую и третью легко различить даже без движения. Один миллиметр сдвига на печатном экземпляре меняет позу; четыре возвращают первую.

<a href="assets/night-shift/moth-poses.svg"><img src="assets/night-shift/moth-poses.svg" width="416" alt="Последовательно: крылья раскрыты, приподняты, почти сомкнулись и снова опускаются."></a>

</details>

<a href="assets/night-shift/bench-master.jpg"><img src="assets/night-shift/ticket-moth.svg" width="300" alt="Билет 3 из 3 — открыть панораму рабочего стола"></a>

### Кинолаборатория

На плёнке — история двух веток. Какие коммиты стали родителями кадра `M`?

<a href="assets/commit-reel.svg"><img src="assets/commit-reel.svg" width="560" alt="От A расходятся линии к B в main и C в edit. Из B и C линии сходятся в M."></a>

<details open>
<summary>Свериться с монтажным листом</summary>

**B и C.** Коммит A — их общий предок, а не родитель M.

</details>

#### Граф коммитов

Та же история в готовой диаграмме Mermaid. Сравни две линии с кинолентой выше.

<p><a href="assets/mermaid/commits.png"><img src="assets/mermaid/commits.png" width="368" alt="От A расходятся main и edit; B и C соединяются в M."></a></p>

#### Терминал в README

<p><a href="assets/facet-count.gif"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/facet-count.png">
  <img src="assets/facet-count.gif" width="520" alt="Терминал: git grep насчитал восемь граней в crystal.stl.">
</picture></a></p>

Команда ищет в STL строки `facet normal` и получает восемь граней. Это повторяющаяся запись терминала, не приглашение выполнить команду в браузере.

#### Партитура пауз

Три GIF на одной шкале. Справа — длительность одного цикла и ссылка на саму запись.

<pre>
 0    2    4    6  <b>t, с</b>  <b>ЛЕНТА</b>
╭┬────┬────┬────┬╮
│····▁▃▇▆▃▁      │ 3,71  <a href="/assets/facet-count.gif">Набор</a>
│··▂▅▅▅▅▂··▁▅▅▅▅▃│ 6,23  <a href="/assets/night-shift/fold.gif">Сгиб</a>
│██████████      │ 4,00  <a href="/assets/aurelia/swim.gif">Медуза</a>
╰────────────────╯
</pre>

Одна клетка — **0,4 с**. Высота — сколько кадров закончилось за это время: `·` — ни одного, `▁`…`█` — от 1 до 8. Пробел — за концом петли.

Первые **2 с** терминал держит на экране ответ «8». У кристалла пауза есть и в середине: развёртка лежит плоско **1,45 с**. У медузы полоска ровная — все 80 кадров длятся по **50 мс**.

[Забрать разметку партитуры](templates/blocks/cue-sheet.md?plain=1) · [построить по своим GIF](atlas/native.md).

#### Видео с перемоткой

Нажми ▶ в `commit_and_push.mp4`: это демонстрация коммита и отправки изменений из LazyGit. Здесь есть пауза и полоса перемотки; ролик не обязан стартовать сам.

https://github.com/user-attachments/assets/031799d1-740d-4cda-90cf-689513fa9860

#### Что осталось за кадром · D2

<a href="assets/staging.svg"><img src="assets/staging.svg" width="600" alt="Схема от руки: git add помещает содержимое файла в индекс, git commit записывает снимок из индекса."></a>

На первом переходе выбранное содержимое попадает в индекс, на втором — в историю. Это готовый рисунок D2, а не ещё один нативный просмотрщик.

#### Шахматный этюд

Ход белых, мат в один. Белые: король g6 и ладья a7. Чёрные: король h8.

<a href="assets/mate-in-one.svg"><img src="assets/mate-in-one.svg" width="430" alt="Белые Крg6 и Лa7 против чёрного Крh8; ход белых."></a>

<details open>
<summary>Проверить свой ход</summary>

**Лa8#**. Ладья даёт шах по восьмой горизонтали и отрезает g8. Белый король держит g7 и h7.

</details>

#### Проявочная

Один хребет, два оттиска. У «Ризографа» краска смещена относительно точечного растра. У «Фосфора» те же вершины светятся на сетке экрана.

<p align="center">
  <a href="assets/relief-riso.svg"><img src="assets/relief-riso.svg" width="340" alt="Ризограф: хребет и коралловое солнце на кремовой бумаге"></a>
  <a href="assets/relief-phosphor.svg"><img src="assets/relief-phosphor.svg" width="340" alt="Фосфор: тот же хребет мятными линиями под янтарным диском"></a>
</p>

#### Картотека красок

<p align="center">
  <a href="assets/inkbook/press.svg"><img src="assets/inkbook/press.svg" width="216" alt="Волнистый оттиск: коралловый диск на кремовой бумаге переходит в янтарный на тёмной."></a>
  <a href="assets/inkbook/blueprint.svg"><img src="assets/inkbook/blueprint.svg" width="216" alt="Чертёж: складки фиолетового веера продолжаются лиловыми гранями на тёмной бумаге."></a>
  <a href="assets/inkbook/orbit.svg"><img src="assets/inkbook/orbit.svg" width="216" alt="Созвездие: изумрудная звезда становится мятной, орбиты сходятся на стыке двух фонов."></a>
</p>

На каждой карточке рисунок пересекает границу двух тем. Число в углу — контраст **текста с фоном**. Краски в каждой ячейке идут в порядке **фон · текст · акцент**.

| Светлая проба | Тёмная проба |
| :--- | :--- |
| **Ризограф**<br>`#FFF1D9` `#292948` `#EF6747` | **Фосфор**<br>`#102622` `#ADF2CB` `#FFD182` |
| **Чертёж**<br>`#F6F3FF` `#261D3C` `#61419A` | **Чертёж**<br>`#211B32` `#FAF5FF` `#D5BAFF` |
| **Созвездие**<br>`#EEF8F3` `#153B30` `#18654E` | **Созвездие**<br>`#142C27` `#F0FCF6` `#A0E8C9` |

У «Ризографа» тёмные буквы на кремовом дают **12,52:1**, а коралл на той же бумаге — только **2,81:1**. Поэтому кораллом напечатан диск, не мелкая подпись.

[Палитру для GIMP (.gpl)](assets/inkbook/inkbook.gpl?raw=true) можно импортировать целиком: в ней 18 подписанных красок. Для сайта есть [CSS-переменные для светлой и тёмной темы](assets/inkbook/inkbook.css) и [пример подключения](atlas/samples/inkbook/).

#### Печатный лист

<a href="atlas/samples/field-sheet.pdf"><img src="atlas/samples/social-preview.png" width="520" alt="Полевой атлас GitHub: печатный лист с огранённым кристаллом, 6 вершин, 12 рёбер, 8 граней."></a>

Это содержимое одностраничного PDF в виде PNG. Та же картинка размером 1280 × 640 подходит для карточки ссылки на репозиторий.

<p align="center">
  <picture><img src="assets/moth-rule.svg" width="428" alt=""></picture>
</p>

## Что умеет README на GitHub

### Оглавление

Выбери экспонат, чтобы открыть его файл.

- **Форма:** [конёк для цилиндрического зеркала](assets/catoptric/sheet-a4.pdf) · [литера G/I/T](assets/shadow-type/git.stl) · [два оттиска одного PNG](assets/twilight/proof.png) · [выкройка кристалла](assets/night-shift/crystal-net.svg) · [кинопетля капсулы](assets/crystal-theatre.gif) · [сетка и свет](assets/crystal-wipe.gif) · [обложка «Север»](assets/polar-cover.svg).
- **Данные:** [перфолента](assets/night-shift/weeks-tape.svg) · [город вкладов](assets/contribution-city.gif) · [отпечаток репозитория](assets/repo-fingerprint.svg) · [маршрут](assets/survey.geojson) · [соседние листы](assets/sheets.topojson) · [размеры файлов](assets/mermaid/file-sizes.png).
- **Движение:** [медуза из стереозаписи](assets/aurelia/swim.gif) · [театр теней](assets/night-shift/moth-projector.svg) · [кинолента](assets/commit-reel.svg) · [терминал](assets/facet-count.gif) · [видео с перемоткой](https://github.com/user-attachments/assets/031799d1-740d-4cda-90cf-689513fa9860).
- **Игры:** [наборный склад (ZIP)](assets/typecase/typecase.zip?raw=true) · [шахматный этюд](assets/mate-in-one.svg).
- **Своё портфолио:** [шаблон проекта](templates/PROJECT-README-TEMPLATE.md) · [шаблон профиля](templates/PROFILE-README-TEMPLATE.md) · [палитры](atlas/samples/palettes.csv).

## Мастерская оформления

### Живой фон: где проходит край

<p><a href="assets/polar-cover.svg"><picture>
  <source media="(max-width: 600px) and (prefers-reduced-motion: no-preference)" srcset="assets/polar-cover-compact.svg">
  <source media="(max-width: 600px)" srcset="assets/polar-cover-compact-still.svg">
  <source media="(prefers-reduced-motion: no-preference)" srcset="assets/polar-cover.svg">
  <img src="assets/polar-cover-still.svg" width="100%" alt="gitEdit — Мастерская README. Северное сияние над грядой гор; название остаётся на месте.">
</picture></a></p>

На обложке **«Север»** посмотри на ближний берег: он сдвигается заметнее дальнего хребта. Световая завеса плывёт чуть вверх, а луна и заголовок стоят на месте. Открывать картинку не нужно. На узком экране луна остаётся в кадре, при системном уменьшении движения браузер выбирает неподвижную обложку.

Это **фон внутри картинки**, а не подложка под Markdown. За обычные заголовки и списки GitHub свой фон поставить не даёт. Для сравнения — тот же пейзаж на отдельной HTML-странице:

<details open>
<summary>Посмотреть, как выглядит фон за настоящим текстом сайта</summary>

<p><a href="assets/polar-page.png"><picture>
  <source media="(max-width: 600px)" srcset="assets/polar-page-compact.png">
  <img src="assets/polar-page.png" width="600" alt="Снимок сайта «Север»: карточка с текстом, за ней пейзаж от края до края экрана, наверху переключатель движения.">
</picture></a></p>

Здесь показан **снимок**. На самой странице текст можно выделить, прокрутить до оттисков и остановить фон, не останавливая прокрутку. Для просмотра выставки покидать README не нужно.

</details>

### Два оттиска одного кольца

<p align="center">
  <a href="assets/ring-pen.svg"><img src="assets/ring-pen.svg" width="340" alt="Контур: объёмное кольцо на кремовой бумаге; линии ложатся по поверхности и прячутся за ближним краем."></a>
  <a href="assets/ring-screen.svg"><img src="assets/ring-screen.svg" width="340" alt="Растр: то же кольцо и отверстие, но тень на фиолетовой бумаге передана плотностью янтарных точек."></a>
</p>

Геометрия и камера одни и те же. **Перо** показывает изгиб линией; **растр** собирает свет из ячеек 4 × 4. Прищурься: отверстие видно на обеих карточках, хотя во второй нет ни одного обводящего штриха.

### Марки вместо меню

<p align="center">
  <a href="assets/crystal.stl"><img src="assets/seal-crystal.svg" width="140" alt="Марка «Кристалл» — открыть STL в просмотрщике GitHub"></a>
  <a href="assets/weekly-skyline.stl"><img src="assets/seal-skyline.svg" width="140" alt="Марка «Квартал» — перейти к башням по неделям"></a>
  <a href="assets/commit-reel.svg"><img src="assets/seal-reel.svg" width="140" alt="Марка «Кинолента» — перейти к графу веток"></a>
</p>

Марки открывают три файла: кристалл и квартал в формате STL и киноленту в SVG. Имя проекта задаёт число лепестков, поворот и краску. У «Кристалла» по окружности медленно идёт надпись, сама розетка и подпись не вращаются.

### Форзац из одной плитки

<a href="assets/tile-frieze.svg"><img src="assets/tile-frieze.svg" width="500" alt="Полоса из девяти на четыре квадрата. В каждом две дуги. Слева вход А, справа четыре пронумерованных выхода."></a>

Квадрат с двумя дугами можно оставить как есть или повернуть на четверть оборота. Получился узор для разделителя глав. **К какому номеру ведёт линия от А?**

<details open>
<summary>Проявить дорожку</summary>

<a href="assets/tile-route.svg"><img src="assets/tile-route.svg" width="500" alt="На том же форзаце пунктир проходит от А к выходу 3."></a>

**А → 3.** Дорожка проходит 30 дуг. Плитки не поменялись: поверх тех же линий напечатан пунктир.

</details>

## Витрина шаблонов

Выбери обложку. «Чертёж» ведёт к сравнению сетки и света, «Созвездие» — к печатной подписи профиля.

<p align="center">
  <a href="assets/crystal-wipe.gif"><img src="assets/cover-project.svg" width="350" alt="Чертёж — перейти к сравнению сетки и света"></a>
  <a href="assets/portfolio-signature.svg"><img src="assets/cover-profile.svg" width="350" alt="Созвездие — открыть карточку профиля"></a>
</p>

### Карточка профиля

<a href="assets/portfolio-signature.svg"><img src="assets/portfolio-signature.svg" width="590" alt="gitEdit — Форма. Свет. Код. Печатная подпись над двухцветной волной."></a>

Верхняя строка задаёт тему мастерской. Ниже — не список навыков, а пример работы с данными: вот что лежит внутри одного проекта.

### Отпечаток репозитория

<p><a href="assets/repo-fingerprint.svg"><picture>
  <source media="(max-width: 600px)" srcset="assets/repo-fingerprint-compact.svg">
  <img src="assets/repo-fingerprint.svg" width="650" alt="Отпечаток gitEdit: 34 файла. Самая крупная группа — assets, вторая — atlas; на телефоне легенда стоит под кругами.">
</picture></a></p>

Один круг — один файл. Площадь соответствует числу байтов, цвет и внешний контур — каталогу первого уровня. Это снимок `gitEdit` на [коммите `11ea344`](https://github.com/overbaffe1/gitEdit/tree/11ea34407408f20f95becf35607f6f0e3b1c6394), **до** добавления этой карты, а не постоянно обновляемый счётчик. Площади посчитаны по размерам Git-блобов до сжатия.

<details open>
<summary>Что за самый большой круг с надписью SVG?</summary>

Это [рисунок «File → Index → Commit»](assets/staging.svg). В этом срезе он занимает 77 397 байт. У соседнего GIF с записью терминала — 61 627 байт. Так по отпечатку можно найти тяжёлую иллюстрацию, не просматривая каталоги.

</details>

### Карманное портфолио

Вместо списка навыков — по одному числу на работу. Нажми число на поле: откроется не главная репозитория, а именно тот кадр, расчёт или фрагмент кода, из которого оно взялось.

<table>
<thead>
<tr><th colspan="2" align="left"><sub>ЛИЧНЫЙ ТИРАЖ · № 01 · overbaffe1</sub><br>Три числа</th></tr>
</thead>
<tbody>
<tr>
<th scope="row" align="center"><a href="https://github.com/overbaffe1/OMLP/blob/1a4aa4a40c62e6b5e06d3d1db4aa0c4e16094e7e/docs/figures/detection.png" title="Термоснимок и маска"><strong>44</strong><br><sub>пикселя</sub></a></th>
<td><sub>02–03 · OMLP</sub><br><strong>След на тепловом кадре</strong><br>В маске кадра VIIRS огнём помечены 44 пикселя. Цветное наложение показывает попадания, пропуски и ложные тревоги детектора.<br><a href="https://github.com/overbaffe1/OMLP/blob/1a4aa4a40c62e6b5e06d3d1db4aa0c4e16094e7e/tools/make_figures.py#L45-L81">Как собран кадр</a></td>
</tr>
<tr>
<th scope="row" align="center"><a href="https://github.com/overbaffe1/CosmoH/blob/6cd3197af0412c22b782d90dbefde266cffdddad/solutions/fuel-contour/docs/evidence/response-grid.csv" title="Таблица расчёта"><strong>35</strong><br><sub>сценариев</sub></a></th>
<td><sub>04–05 · CosmoH</sub><br><strong>Цена опоздания</strong><br>При полном срыве поставки заказ в день сбоя закрывает дефицит. Если отложить заказ на 90 дней, не хватит 14,73 т.<br><a href="https://github.com/overbaffe1/CosmoH/blob/6cd3197af0412c22b782d90dbefde266cffdddad/solutions/fuel-contour/docs/evidence/response-grid.svg">Матрица сценариев</a></td>
</tr>
<tr>
<th scope="row" align="center"><a href="https://github.com/overbaffe1/MyWorkAiBrain/blob/3cbd01a7c9b6fa174be3dc6f96419df6f2db1db2/presentations/cantillon/models/make_models.py#L445-L463" title="Сборка струн арфы"><strong>13</strong><br><sub>струн</sub></a></th>
<td><sub>06–07 · MyWorkAiBrain</sub><br><strong>Глиссандо на слайде</strong><br>У каждой струны арфы своя кость. Колебание идёт по струнам и обратно. В PowerPoint движется сама модель, не видео.<br><a href="https://github.com/overbaffe1/MyWorkAiBrain/blob/3cbd01a7c9b6fa174be3dc6f96419df6f2db1db2/exports/cantillon-3d-presentation.pptx?raw=true">Презентация (.pptx)</a></td>
</tr>
</tbody>
</table>

Номера рядом с названиями проектов — страницы карманной книги. Вот разворот **04–05** из готового печатного листа:

<a href="assets/pocket-folio/issue-a4.pdf"><img src="assets/pocket-folio/spread.png" width="480" alt="Разворот CosmoH. Слева 35 отметок в пяти рядах, заполненная означает оставшийся дефицит. Справа объяснение и QR на исходный CSV."></a>

[Скопировать блок в профиль](templates/blocks/pocket-folio.md?plain=1) · [лист A4 для печати (PDF)](assets/pocket-folio/issue-a4.pdf?raw=true) · [как сложить книжку или выпустить свою](atlas/samples/pocket_folio/). Один лист, один разрез, восемь страниц. На бумаге к источникам ведут QR-коды.

### Витрина визуальных находок — полистай и забирай

Хочешь что-то необычное, анимированное и сразу красивое? Все эти SVG живут прямо в репозитории — без внешних серверов, печатаются и уважают `prefers-reduced-motion`.

<p align="center"><a href="assets/neon-pill.svg"><img src="assets/neon-pill.svg" width="560" alt="Три неоновые пилюли — кейс, отпечаток, 3D-студия. Нажми любую."></a></p>

**Неоновые пилюли** — круглые кнопки с градиентом и мягким свечением. Три ссылки в одном файле. Меняешь текст, цвет и `href` — получаешь свои. [Исходник SVG](assets/neon-pill.svg) · как и у [марок проекта](assets/seal-crystal.svg), только ярче.

<p align="center"><a href="assets/orbit-stack.svg"><img src="assets/orbit-stack.svg" width="680" alt="Орбита стека: восемь технологий на двух кольцах вокруг ядра STACK, кольца медленно вращаются."></a></p>

**Орбита стека** — 8 технологий на двух вращающихся кольцах. Иконки остаются прямо, пока орбиты крутятся. Чистый SVG+CSS, без JS и внешних картинок. [Файл](assets/orbit-stack.svg) · пересобрать: `python3 atlas/samples/orbit-stack.py` · альтернатива плоской стене [skillicons](https://skillicons.dev).

<p align="center"><a href="assets/glass-panel.svg"><img src="assets/glass-panel.svg" width="680" alt="Стеклянная панель — полупрозрачное стекло с размытыми цветовыми пятнами позади."></a></p>

**Стеклянная панель** — модный glassmorphism: размытые пятна + полупрозрачное стекло. Меняешь заголовок и бейджи — готова шапка или карточка секции. [Файл](assets/glass-panel.svg) · пересобрать: `python3 atlas/samples/glass-panel.py`.

<p align="center"><a href="assets/pixel-night.svg"><img src="assets/pixel-night.svg" width="640" alt="Пиксельная ночь: город из блоков, над ним парит призрак, окна мерцают, звёзды мигают."></a></p>

**Пиксельная ночь** — ретро-пиксель-арт: город из блоков, призрак парит и моргает, окна и звёзды мерцают. Каждый пиксель — прямоугольник, анимация — чистый SMIL, без веб-шрифтов. [Файл](assets/pixel-night.svg) · пересобрать: `python3 atlas/samples/pixel-night.py` · идея из [pixel-profile](https://github.com/sknoyon324234234234/pixel-profile), рисунок свой.

<p align="center"><a href="assets/hologram-card.svg"><img src="assets/hologram-card.svg" width="680" alt="Голографическая карточка: слева проектор с вращающимся глобусом и орбитами, справа имя и теги, луч сканирует голограмму."></a></p>

**Голографическая карточка** — проектор с вращающимся глобусом-паутинкой, две орбиты и бегущий сканирующий луч. Справа — имя и теги с мягким свечением. Всё — один SVG, без внешних картинок. [Файл](assets/hologram-card.svg) · пересобрать: `python3 atlas/samples/hologram-card.py`.

<p align="center"><a href="assets/equalizer.svg"><img src="assets/equalizer.svg" width="680" alt="Эквалайзер — восемь столбиков танцуют с разным темпом как аудио-метр."></a></p>

**Эквалайзер** — 8 столбиков с десинхронизированной анимацией, как у DJ-календаря. Каждый свой `dur` и `delay`, чистый CSS, без JS, уважает `prefers-reduced-motion`. [Файл](assets/equalizer.svg) · пересобрать: `python3 atlas/samples/equalizer.py` · идея из [eq-visualizer](https://github.com/bryanhamiltondev/eq-visualizer).

<p align="center"><a href="assets/terminal-block.svg"><img src="assets/terminal-block.svg" width="680" alt="Терминал — команды whoami, cat stack.txt, ls projects печатаются одна за другой, курсор мигает."></a></p>

**Терминал-блок** — окно zsh с набором команд: `whoami → cat stack.txt → ls projects`. Каждая строка появляется с задержкой, финальный курсор моргает. Чистый SMIL (`<animate>` на opacity), без внешних шрифтов. [Файл](assets/terminal-block.svg) · пересобрать: `python3 atlas/samples/terminal-block.py` · вдохновлён [terminal-typing-svg](https://github.com/VaidikV/terminal-typing-svg) и [terminal-readme](https://github.com/Grawty/terminal-readme), рисунок свой.

<p align="center"><a href="assets/liquid-blob.svg"><img src="assets/liquid-blob.svg" width="680" alt="Жидкая капля — одна форма морфит между четырьмя состояниями, глаза моргают."></a></p>

**Жидкая капля** — один путь морфит между 4 состояниями по `d` (SMIL), два глаза-спутника тоже танцуют. Маслянистый градиент + моргание. [Файл](assets/liquid-blob.svg) · пересобрать: `python3 atlas/samples/liquid-blob.py` · техника из [bloub](https://github.com/blackscythe123/bloub) и [SVG-Morph](https://github.com/JulianCallejas/SVG-Morph), формы свои.

<p align="center"><a href="assets/wave-divider.svg"><img src="assets/wave-divider.svg" width="680" alt="Волнистый разделитель с бегущей кометой."></a></p>

**Волнистый разделитель** — волна с бегущим `stroke-dash` и кометой (`animateMotion` по пути). Ставишь между секциями вместо `<hr>`. [Файл](assets/wave-divider.svg) · `python3 atlas/samples/wave-divider.py` · 908 байт.

<p align="center"><a href="assets/radar-skills.svg"><img src="assets/radar-skills.svg" width="420" alt="Радар скиллов — шестиугольник, заполнение морфит."></a></p>

**Радар скиллов** — 6 осей, заливка морфит по `points` за 4с. Меняешь точки — меняешь стек. [Файл](assets/radar-skills.svg) · `python3 atlas/samples/radar-skills.py`

<p align="center"><a href="assets/timeline-journey.svg"><img src="assets/timeline-journey.svg" width="680" alt="Таймлайн пути — линия зажигает вехи."></a></p>

**Таймлайн пути** — линия 2.8с (`stroke-dashoffset`), точки всплывают по очереди. [Файл](assets/timeline-journey.svg) · `python3 atlas/samples/timeline-journey.py`

<p align="center"><a href="assets/marquee-icons.svg"><img src="assets/marquee-icons.svg" width="680" alt="Бегущая строка иконок — 8 скиллов едут влево."></a></p>

**Бегущая строка** — 8 пилюль едут влево 8с, бесшовный луп (`translate -240`). Чистый SVG. [Файл](assets/marquee-icons.svg) · `python3 atlas/samples/marquee-icons.py` · идея из [icon-marquee](https://github.com/topics/icon-marquee)

<p align="center"><a href="assets/ascii-portrait.svg"><img src="assets/ascii-portrait.svg" width="680" alt="ASCII-портрет — монохромный портрет и neofetch-карточка печатаются."></a></p>

**ASCII-портрет** — монохромный портрет из `⣿⣤⣿` + neofetch-карточка рядом, печатаются построчно. [Файл](assets/ascii-portrait.svg) · `python3 atlas/samples/ascii-portrait.py` · идея из [ASCII Portrait guide](https://www.avivashishta.com/blog/build-animated-github-profile-readme)

<p align="center"><a href="assets/heatmap-wave.svg"><img src="assets/heatmap-wave.svg" width="680" alt="Heatmap волна — календарь проявляется по диагонали."></a></p>

**Heatmap-волна** — 53 недели, клетки `10×10 rx=2`, диагональный reveal 0.3с каждая. [Файл](assets/heatmap-wave.svg) · `python3 atlas/samples/heatmap-wave.py` · цвета как у GitHub (Less→More)

<p align="center"><a href="assets/spotify-card.svg"><img src="assets/spotify-card.svg" width="680" alt="Now Playing карточка — обложка, прогресс-бар и 4 столбика-эквалайзера."></a></p>

**Now Playing** — карточка трека с 4 столбиками-эквалайзером (0.7-0.9с). Инлайн-обложка как в [spotify-readme-card](https://github.com/GautamVhavle/spotify-readme-card), но без бэкенда. [Файл](assets/spotify-card.svg) · `python3 atlas/samples/spotify-card.py`

<p align="center"><a href="assets/waka-bar.svg"><img src="assets/waka-bar.svg" width="680" alt="Waka-полоска — языки по часам кодинга."></a></p>

**Waka-полоска** — 5 языков stacked bar, 32h 14m. [Файл](assets/waka-bar.svg) · `python3 atlas/samples/waka-bar.py`

<p align="center"><a href="assets/trophy-shelf.svg"><img src="assets/trophy-shelf.svg" width="680" alt="Полка трофеев — 4 карточки достижений."></a></p>

**Полка трофеев** — 4 карточки: First PR, Streak 42, 100 Commits, Launch. Меняешь эмодзи/текст. [Файл](assets/trophy-shelf.svg) · `python3 atlas/samples/trophy-shelf.py` · как [github-profile-trophy](https://github.com/ryo-ma/github-profile-trophy)

<p align="center"><a href="assets/neofetch-card.svg"><img src="assets/neofetch-card.svg" width="680" alt="Neofetch-карточка — ключ/значение рядом с ASCII-артом."></a></p>

**Neofetch-карточка** — `OS/Host/Stack/Uptime` слева, ASCII-арт + STATS справа. [Файл](assets/neofetch-card.svg) · `python3 atlas/samples/neofetch-card.py`

<p align="center"><a href="assets/commit-pulse.svg"><img src="assets/commit-pulse.svg" width="680" alt="Commit Pulse — изометрический монолит, столбики пульсируют."></a></p>

**Commit Pulse** — изометрический монолит: каждый день = столп, высота = коммиты, пульс 1-1.2с. [Файл](assets/commit-pulse.svg) · `python3 atlas/samples/commit-pulse.py` · идея из [CommitPulse](https://commitpulse.vercel.app/) + [github-city](https://github.com/Zain1024/github-city)

<p align="center"><a href="assets/neon-stadium.svg"><img src="assets/neon-stadium.svg" width="680" alt="Neon Stadium — календарь как стадион с неоновой петлёй."></a></p>

**Neon Stadium** — календарь как 3D-стадион, неоновая петля бежит по контуру (`stroke-dashoffset` 1с). [Файл](assets/neon-stadium.svg) · `python3 atlas/samples/neon-stadium.py` · идея [Neon Arena](https://github.com/SandeepKomal/neon-arena)

<p align="center"><a href="assets/contrib-galaxy.svg"><img src="assets/contrib-galaxy.svg" width="680" alt="Contribution Galaxy — звёзды-коммиты кружатся как галактика."></a></p>

**Contribution Galaxy** — каждый коммит = звезда на орбите, закрутка 6-10с. [Файл](assets/contrib-galaxy.svg) · `python3 atlas/samples/contrib-galaxy.py` · альтернатива плоскому heatmap

<p align="center"><a href="assets/drago-card.svg"><img src="assets/drago-card.svg" width="680" alt="Drago — дракон эволюционирует, HUD уровня."></a></p>

**Drago** — дракон-питомец `🐉` парит (1.4с), орбита 12с, полоса опыта пульсирует. [Файл](assets/drago-card.svg) · `python3 atlas/samples/drago-card.py` · идея [Drago](https://github.com/topics/drago)

<p align="center"><a href="assets/typing-banner.svg"><img src="assets/typing-banner.svg" width="680" alt="Печатающий баннер — градиентный текст с мигающим курсором."></a></p>

**Печатающий баннер** — градиент `7c3aed→06b6d4` + курсор `blink 0.8с`, без внешних API. [Файл](assets/typing-banner.svg) · `python3 atlas/samples/typing-banner.py` · как [readme-typing-svg](https://github.com/DenverCoder1/readme-typing-svg), но селф-хостед

> Синий 3D-просмотрщик уже есть — это [кристалл в STL](assets/crystal.stl). Открой его в GitHub, он крутится прямо на странице без твоего кода. Новые штуки выше — такая же идея: открыл файл и смотри, без установок. Хочешь анимированную шапку извне — бери [волну+печаталку](templates/ANIMATED-HEADER-TEMPLATE.md).

### Склад одной строкой

Нужна волна, печаталка или стена скиллов за 30 секунд? В [складе](atlas/sklad.md) — 8 готовых строк: шапка-волна, печатающий текст, скиллы, бейджи, статистика, змейка, город и трофеи. Копируешь строку, меняешь `USER`. Без сборки. Если нужна печать без внешних картинок — бери [блоки без картинок](templates/blocks/).

## Afterlight · ещё двенадцать способов удивить

Не только синий STL: оптика, математические узоры, жидкие формы, бумага и набор текста по кривой. Новый зал целиком локальный — ни сервера статистики, ни JavaScript, ни внешних шрифтов. **Все старые экспонаты остаются на месте.** Здесь нет выдуманных метрик аккаунта: это декоративные и учебные рисунки.

Семь карточек двигаются через CSS, пять остаются статичными. При системном `prefers-reduced-motion: reduce` движение новых карточек отключается; рисунок не пропадает. Клик по любой карточке открывает её файл, а не запускает приложение. Встроенные в SVG ссылки не становятся отдельными кнопками внутри `<img>`.

### 01 · Муаровый интерферометр

<p align="center"><a href="assets/afterlight/moire.svg"><img src="assets/afterlight/moire.svg" width="900" alt="Две тонкие бирюзовая и коралловая решётки образуют крупные полосы муара при изменении угла."></a></p>

Большой рисунок рождается из двух маленьких шагов сетки. Одна решётка медленно поворачивается, и полосы биений плывут поперёк карточки. `clipPath` удерживает линии в окне. Подойдёт для оптической заставки; если частый узор утомляет глаза, переходи к спокойному шёлку ниже. [Взять SVG](assets/afterlight/moire.svg).

### 02 · Маятниковая волна

<p align="center"><a href="assets/afterlight/pendulum.svg"><img src="assets/afterlight/pendulum.svg" width="900" alt="Шестнадцать маятников с постепенно растущей частотой складываются в бегущие волны."></a></p>

Каждый следующий маятник делает на одно колебание в минуту больше: от 18 до 33. Общий ритм постепенно распадается и снова собирается. Никаких покадровых GIF: геометрия одна, периоды CSS разные. Это стилизованные осцилляторы, не физический симулятор. [Взять SVG](assets/afterlight/pendulum.svg).

### 03 · Автограф гармонического маятника

<p align="center"><a href="assets/afterlight/harmonograph.svg"><img src="assets/afterlight/harmonograph.svg" width="900" alt="Три тонкие затухающие кривые с отношением частот 3 к 4 постепенно прорисовывают ажурный автограф."></a></p>

Гармонограф рисует сложную подпись из двух синусоид. Здесь линия проявляется **один раз**, затем остаётся на бумаге — полезная альтернатива бесконечному миганию. В режиме уменьшения движения сразу виден готовый узор. [Взять SVG](assets/afterlight/harmonograph.svg).

### 04 · Подсолнух из золотого угла

<p align="center"><a href="assets/afterlight/phyllotaxis.svg"><img src="assets/afterlight/phyllotaxis.svg" width="900" alt="420 семян расположены по спирали с золотым углом 137,507764 градуса; справа формула радиуса."></a></p>

Никакой ручной раскладки: $r_n=5\sqrt{n}$, угол растёт на $\pi(3-\sqrt5)$ на каждом шаге. Получается живой знак для математического профиля. [SVG](assets/afterlight/phyllotaxis.svg) · [тот же алгоритм с сохранённым результатом в notebook](assets/afterlight/phyllotaxis.ipynb).

### 05 · Топографический шёлк

<p align="center"><a href="assets/afterlight/contours.svg"><img src="assets/afterlight/contours.svg" width="900" alt="27 плавных бирюзовых линий огибают две условные возвышенности на тёмном фоне."></a></p>

Спокойная статичная обложка: рельеф похож на складки ткани или изолинии. Это аналитические кривые, не карта реальной местности. Можно использовать как фон раздела без тяжёлой фотографии и без анимации. [Взять SVG](assets/afterlight/contours.svg).

### 06 · Жидкий логотип из метасфер

<p align="center"><a href="assets/afterlight/metaballs.svg"><img src="assets/afterlight/metaballs.svg" width="900" alt="Семь бирюзовых капель поднимаются и опускаются, соединяясь в общую жидкую форму."></a></p>

Секрет слипания — не морфинг контура: `feGaussianBlur` размывает круги, а `feColorMatrix` повышает контраст их альфа-канала. Получается единая капля. SVG-фильтры могут слегка отличаться между браузерами; отдельный файл пригодится для проверки и настройки. [Взять SVG](assets/afterlight/metaballs.svg).

### 07 · Гильоширная печать

<p align="center"><a href="assets/afterlight/guilloche.svg"><img src="assets/afterlight/guilloche.svg" width="900" alt="Две ажурные розетки, бирюзовая и коралловая, с семнадцатью лепестками и концентрическими окружностями."></a></p>

Графика как на банкноте или сертификате: радиус окружности промодулирован ещё одной косинусоидой. Неподвижная тонкая линия хорошо работает в печати и не зависит от стороннего генератора. Меняй число лепестков, радиус и толщину пера. [Взять SVG](assets/afterlight/guilloche.svg).

### 08 · Плитка, которая перестраивает лабиринт

<p align="center"><a href="assets/afterlight/truchet.svg"><img src="assets/afterlight/truchet.svg" width="900" alt="36 дуг на регулярной сетке поворачиваются с разными задержками и меняют общий узор."></a></p>

Один модуль — четверть окружности. Сдвиг фаз поворота меняет весь орнамент без смены самих плиток. В отличие от прежнего печатного форзаца, этот образец показывает медленную перестройку геометрии. [Взять SVG](assets/afterlight/truchet.svg).

### 09 · Заголовок на волне

<p align="center"><a href="assets/afterlight/textpath.svg"><img src="assets/afterlight/textpath.svg" width="900" alt="Надпись «Текст может идти не по прямой» набрана вдоль волнистой кривой; ниже идёт мелкая строка."></a></p>

`textPath` укладывает обычный SVG-текст на кривую Безье. Это статичная типографика без веб-шрифта, не картинка из конструктора логотипов. Хорошо для шапки секции; доступную текстовую подпись всё равно оставляем рядом. [Взять SVG](assets/afterlight/textpath.svg).

### 10 · Проволочный объём без просмотрщика

<p align="center"><a href="assets/afterlight/spirograph.svg"><img src="assets/afterlight/spirograph.svg" width="900" alt="Четырнадцать бирюзовых и коралловых эллипсов пересекаются, создавая иллюзию прозрачного объёмного тела."></a></p>

Ни STL, ни WebGL: глубина возникает от наложения проекций эллипсов. Это **не вращаемая 3D-модель**, зато рисунок работает как обычная статичная иллюстрация прямо в README. [Взять SVG](assets/afterlight/spirograph.svg).

### 11 · Фазовые дорожки

<p align="center"><a href="assets/afterlight/phase.svg"><img src="assets/afterlight/phase.svg" width="900" alt="Девять пунктирных синусоид со сдвигом фазы: штрихи текут вдоль неподвижных траекторий."></a></p>

Траектории не меняются — движется только `stroke-dashoffset`. Удобно показать направление потока между блоками или заменить обычную горизонтальную черту. При отключённой анимации остаётся многослойная волна. [Взять SVG](assets/afterlight/phase.svg).

### 12 · Цифровая бумага

<p align="center"><a href="assets/afterlight/paper.svg"><img src="assets/afterlight/paper.svg" width="900" alt="Тёплый бумажный лист с синими и кирпичными штрихами и тонким процедурным зерном."></a></p>

Зерно создаёт `feTurbulence`, а не загруженная текстура. Фиксированный seed делает перепечатку воспроизводимой. Никакого мигания: статичная цифровая гравюра для тех, кто предпочитает бумажный README неону. [Взять SVG](assets/afterlight/paper.svg).

### За дверью README · ещё три настоящих просмотрщика

| Открыть экспонат | Что делает сам GitHub | Честная граница |
| --- | --- | --- |
| [Каталог CSV](assets/afterlight/catalog.csv) · [тот же TSV](assets/afterlight/catalog.tsv) | Показывает таблицу и поиск по строкам | Это отдельная страница файла, не фильтр внутри этой таблицы |
| [Блокнот с подсолнухом](assets/afterlight/phyllotaxis.ipynb) | Показывает код и сохранённый графический вывод | Python и интерактивный JavaScript в GitHub не запускаются |
| [Схема выбора формата `.mmd`](atlas/samples/afterlight/surfaces.mmd) | Рисует Mermaid при открытии файла | Для README здесь оставлены обычные картинки вместо новых тяжёлых встраиваний |

Помимо этого уже есть [карта GeoJSON](assets/survey.geojson), [карта TopoJSON](assets/sheets.topojson), [PDF-лист](atlas/samples/field-sheet.pdf) и [STL](assets/crystal.stl). Это разные встроенные просмотрщики, а не варианты одного синего 3D-окна. Поддерживаемые форматы и ограничения описаны в GitHub Docs. [1](https://docs.github.com/en/repositories/working-with-files/using-files/working-with-non-code-files)

### Ещё дальше: что нашлось при исследовании

Не только бейджи и печаталки: [Pac-Man по вкладам](https://github.com/abozanona/pacman-contribution-graph), [модульные метрики](https://github.com/lowlighter/metrics), [граф истории звёзд](https://github.com/star-history/star-history), [автолента блога](https://github.com/gautamkrishnar/blog-post-workflow), [постановочные записи терминала VHS](https://github.com/charmbracelet/vhs) и [код-плакаты Silicon](https://github.com/Aloxaf/silicon). Это инструменты для генерации контента, не исполняемые виджеты README. Для динамики потребуется свой процесс обновления; чужие API сюда намеренно не подключены.

**Разбор, ограничения и источники:** [исследование Afterlight](atlas/afterlight.md). Там же — `picture` для темы/ширины/уменьшения движения, осторожный разбор `foreignObject`, способы оформления без картинок и список того, что README не разрешает. Новые карточки пересобираются одной командой без зависимостей:

```sh
python3 atlas/samples/afterlight/generate.py
```

[Генератор](atlas/samples/afterlight/generate.py) · [каталог размеров](assets/afterlight/catalog.csv)

## Алгоритмарий · находки из чужих GitHub, рисунки свои

Продолжаем исследовать не только готовые украшения, но и **как они устроены**. Посмотрел исходники GeoPattern, snk, Readme Typing SVG и GitHub Readme Stats: генерацию узоров из строки, превращение последовательности ходов в SVG, анимационные шаблоны и компоновку карточек. [Разбор конкретных файлов с закреплёнными коммитами](atlas/algorithmarium.md).

Ниже — восемь новых собственных иллюстраций. Чужой код и картинки не перенесены. Вместо ещё одного набора неоновых виджетов — светлый бумажный зал: семь статичных построений и одна линия, которая рисуется один раз. Алгоритмы действительно вычисляются генератором, а не изображаются произвольным орнаментом.

### 01 · Клеточный гобелен · Rule 90

<p align="center"><a href="assets/algorithmarium/rule90.svg"><img src="assets/algorithmarium/rule90.svg" width="900" alt="Фрактальный треугольный узор из 55 поколений клеточного автомата с одной начальной клеткой."></a></p>

Каждый новый бит — XOR двух соседей из прошлого ряда. Из одной клетки рождается целый тканый орнамент. Подойдёт для бордюра или шапки низкоуровневого проекта; это не замаскированная статистика вкладов. [Взять SVG](assets/algorithmarium/rule90.svg).

### 02 · Одна линия заполняет квадрат

<p align="center"><a href="assets/algorithmarium/hilbert.svg"><img src="assets/algorithmarium/hilbert.svg" width="900" alt="Четыре первых порядка кривой Гильберта: линия всё плотнее проходит по квадратной сетке."></a></p>

Кривая Гильберта, порядки 1–4: от 4 до 256 точек, без пропусков клеток и скачков между соседними шагами. Линия рисуется один раз; при уменьшении движения сразу виден готовый рисунок. Хороший заголовок для проекта о пространственных индексах. [Взять SVG](assets/algorithmarium/hilbert.svg).

### 03 · Сортировка как плетение кос

<p align="center"><a href="assets/algorithmarium/sorting.svg"><img src="assets/algorithmarium/sorting.svg" width="900" alt="Десять линий отслеживают числа при пузырьковой сортировке: беспорядочный вход слева превращается в порядок справа."></a></p>

Каждое пересечение соответствует реальному обмену соседних элементов bubble sort. Можно проследить судьбу любого числа от входа до результата. Это вычисленная трасса алгоритма, а не декоративная сеть и не график производительности. [Взять SVG](assets/algorithmarium/sorting.svg).

### 04 · Закулисье кривой Безье

<p align="center"><a href="assets/algorithmarium/bezier.svg"><img src="assets/algorithmarium/bezier.svg" width="900" alt="Синяя кубическая кривая, контрольный многоугольник и три красных построения де Кастельжо."></a></p>

Кривая не возникает из воздуха: повторяем линейную интерполяцию, пока не останется одна точка. Здесь видны контрольные точки и промежуточные отрезки для трёх значений t. Вариант для документации графической библиотеки или векторного редактора. [Взять SVG](assets/algorithmarium/bezier.svg).

### 05 · Как синус становится прямоугольником

<p align="center"><a href="assets/algorithmarium/fourier.svg"><img src="assets/algorithmarium/fourier.svg" width="900" alt="Три графика на одной шкале: сумма одной, трёх и девяти нечётных гармоник приближает прямоугольный сигнал."></a></p>

Одна формула, три уровня детализации. Чем больше нечётных гармоник, тем прямоугольнее сигнал; выбросы у скачков — эффект Гиббса. Научный README можно украсить настоящей математикой, а не случайной кардиограммой. [Взять SVG](assets/algorithmarium/fourier.svg).

### 06 · Витраж ближайших соседей

<p align="center"><a href="assets/algorithmarium/voronoi.svg"><img src="assets/algorithmarium/voronoi.svg" width="900" alt="Пастельная мозаика из 23 многоугольных ячеек Вороного с отмеченными точками-зёрнами."></a></p>

Каждая область принадлежит ближайшему зерну. Генератор сам отсекает многоугольники полуплоскостями — без графической библиотеки и без картинки с чужого сайта. Получается спокойная геометрическая обложка; координаты учебные. [Взять SVG](assets/algorithmarium/voronoi.svg).

### 07 · Рекурсивный гербарий

<p align="center"><a href="assets/algorithmarium/tree.svg"><img src="assets/algorithmarium/tree.svg" width="900" alt="Синее дерево с зелёными тонкими веточками; справа указаны угол ветвления, масштаб и число сегментов."></a></p>

Восемь уровней, 255 сегментов, одна рекурсивная функция. Параметры угла и уменьшения длины превращают строгую схему в эмблему. Это иллюстрация двоичной рекурсии, не физическая модель ботаники. [Взять SVG](assets/algorithmarium/tree.svg).

### 08 · Два источника — целое поле полос

<p align="center"><a href="assets/algorithmarium/interference.svg"><img src="assets/algorithmarium/interference.svg" width="900" alt="Точечное поле показывает интерференционные полосы от двух синфазных источников; размер точек меняется по интенсивности."></a></p>

Здесь не муар двух сеток, а вычисленная разность расстояний до двух источников. Интенсивность показана размером точек. Учебная модель без затухания и препятствий — для акустического или оптического проекта, без шейдера в браузере. [Взять SVG](assets/algorithmarium/interference.svg).

**Повторить весь зал:** `python3 atlas/samples/algorithmarium/generate.py` — стандартная библиотека Python, без внешних API, токенов и шрифтов. [Генератор](atlas/samples/algorithmarium/generate.py) · [каталог размеров CSV](assets/algorithmarium/catalog.csv) · [исследование чужих репозиториев и объяснения алгоритмов](atlas/algorithmarium.md).

У всех новых иллюстраций есть текстовое описание, собственная подложка и самостоятельный SVG-файл. Внутри README это изображения, не интерактивные приложения. Настоящий поиск по каталогу открывается на странице CSV, а не в картинке. Старые залы, карты, видео и модели ниже остаются без изменений.

## Кабинет данных · репозиторий рисует сам себя

Можно украсить README **собственными файлами**, не подключая ещё один сервер статистики. Здесь — шесть разных взглядов на одну честную выборку: **12 файлов, по одному на формат; это не весь репозиторий и не объём загрузки README**. Все размеры, байты и доли вычислены из содержимого, а не придуманы для красоты.

Изучены исходники D3 Hierarchy и GitHub OCTO Repo Visualizer, а также объяснения диаграмм в Dust. [Что именно посмотрено и какие приёмы взяты на заметку](atlas/cabinet.md). Чужие код и графика не копировались; новый генератор свой, без зависимостей и API.

### 01 · Карта площадей вместо списка мегабайтов

<p align="center"><a href="assets/cabinet/files.csv"><img src="assets/cabinet/treemap.svg" width="960" alt="Treemap двенадцати выбранных файлов: площадь каждого прямоугольника пропорциональна его размеру в байтах; справа легенда."></a></p>

Большой файл действительно занимает больше площади. WAV и ZIP видны сразу, а маленькие текстовые материалы превращаются в тонкие плитки. Цвет связан с кодом файла в легенде. Клик открывает **таблицу с точными числами**, а не приложение внутри SVG. [Сам SVG](assets/cabinet/treemap.svg).

### 02 · Кольцевой атлас форматов

<p align="center"><a href="assets/cabinet/donut.svg"><img src="assets/cabinet/donut.svg" width="960" alt="Кольцевая диаграмма распределяет сумму байтов выборки по двенадцати форматам; легенда содержит проценты и байты."></a></p>

SVG, PNG, GIF, STL, GeoJSON, TopoJSON, TTF, WAV, PDF, notebook, CSV и ZIP — одна коллекция, разные носители. Сектор показывает **долю байтов**, не число файлов, популярность языка или важность экспоната. У мелких форматов есть точная подпись, даже если сектор почти незаметен. [Исходные данные](assets/cabinet/files.csv).

### 03 · Лестница Парето

<p align="center"><a href="assets/cabinet/pareto.svg"><img src="assets/cabinet/pareto.svg" width="960" alt="Столбики файлов расположены по убыванию размера; линия показывает накопленную долю общей суммы и достигает ста процентов."></a></p>

Какие несколько файлов определяют почти весь размер выборки? Столбики отсортированы по байтам, а линия суммирует доли слева направо. **У столбиков и линии разные шкалы**, они подписаны отдельно. Это иллюстрация состава материалов, не замер производительности страницы. [Расшифровать коды](assets/cabinet/files.csv).

### 04 · Лаборатория сжатия

<p align="center"><a href="assets/cabinet/compression.svg"><img src="assets/cabinet/compression.svg" width="960" alt="Двенадцать горизонтальных полос сравнивают размер каждого файла после zlib level 9 с его исходным размером."></a></p>

Текст и уже сжатая картинка ведут себя по-разному. Генератор действительно сжимает содержимое каждого файла через zlib level 9 и показывает остаток в процентах. Это **не HTTP-размер GitHub**, не gzip/Brotli и не рекомендация повторно архивировать всё подряд. Версия zlib записана в [JSON измерений](assets/cabinet/measurements.json).

### 05 · Паспорт первых байтов

<p align="center"><a href="assets/cabinet/headers.svg"><img src="assets/cabinet/headers.svg" width="960" alt="Матрица показывает первые шестнадцать байтов каждого из двенадцати файлов: hex-значения напечатаны внутри цветных клеток."></a></p>

У форматов появляется собственное лицо: PNG начинается иначе, чем WAV, PDF или ZIP. Цвет не заменяет данные — каждый байт напечатан в hex. Это не универсальный детектор форматов и не криптографический хеш; настоящие SHA-256 сохранены в [CSV-паспорте](assets/cabinet/files.csv).

### 06 · Байтовый спектр

<p align="center"><a href="assets/cabinet/spectrum.svg"><img src="assets/cabinet/spectrum.svg" width="960" alt="Четыре гистограммы SVG, PNG, TTF и WAV показывают доли байтов в шестнадцати диапазонах от 00–0F до F0–FF."></a></p>

Рисуем не случайный эквалайзер, а распределение настоящих байтов. На всех четырёх графиках единая шкала: высота соответствует доле байтов файла от 0 до 100%. Сумма корзин проверяется тестами. По рисунку нельзя делать выводы о шифровании, безопасности или качестве материала. [Числа по всем 12 файлам](assets/cabinet/measurements.json).

**Пересобрать кабинет:** `python3 atlas/samples/cabinet/generate.py`. [Генератор](atlas/samples/cabinet/generate.py) · [разбор других GitHub, ограничения и рецепт переноса](atlas/cabinet.md). Это статичные SVG без скриптов, сторонних серверов и шрифтов; оригиналы не изменяются. Новый зал не входит в свою выборку, поэтому перепечатка не запускает бесконечный цикл изменения размеров.

## Печатная комната · один объём, шесть графических языков

Украсить README можно не только новой фигурой, но и **новым способом её напечатать**. Один и тот же тор ниже превращается в одноцветный оттиск, газетные точки, пиксельный растр, ASCII, штриховую гравюру и контуры. Объём вычислен собственным маленьким SDF-рендерером на Python — без фотографии, внешних моделей, WebGL и библиотек изображений.

Изучены исходники [ascii-image-converter](https://github.com/TheZoraiz/ascii-image-converter), [dither](https://github.com/makeworld-the-better-one/dither) и [Primitive](https://github.com/fogleman/primitive). [Разбор конкретных файлов и границ заимствованных идей](atlas/printroom.md): код и графика здесь свои, чужие реализации и шрифты не переносились.

### 01 · Индиговый оттиск

<p align="center"><a href="assets/printroom/indigo.svg"><img src="assets/printroom/indigo.svg" width="960" alt="Наклонённый объёмный тор напечатан шестнадцатью оттенками индиго на тёплой бумаге; видны освещённая поверхность и тень."></a></p>

Ограничиваем палитру, а не форму. Исходные 128 × 80 отсчётов превращаются в 16 тонов, одинаковые соседние значения объединяются в полоски. Можно сделать свою монохромную заставку без загружаемой текстуры. Это стилизация, не физический процесс цианотипии. [Числа исходного изображения PGM](assets/printroom/source.pgm).

### 02 · Газетная полутоновая печать

<p align="center"><a href="assets/printroom/halftone.svg"><img src="assets/printroom/halftone.svg" width="960" alt="Тот же тор собран из регулярной сетки одноцветных круглых точек: маленьких на свету и крупных в тени."></a></p>

Никакой полупрозрачной заливки — только круги одной краской. Темнота кодируется **площадью точки**, поэтому радиус растёт как квадратный корень. Векторная версия газетного растра для обложки или логотипа. Не случайное рассеивание точек: сетка намеренно регулярная.

### 03 · Два цвета, много тонов

<p align="center"><a href="assets/printroom/bayer.svg"><img src="assets/printroom/bayer.svg" width="960" alt="Тор показан пиксельным узором Bayer: каждый отсчёт — либо тёмный квадрат, либо светлая бумага, без промежуточных заливок."></a></p>

Пороговая матрица Bayer 4 × 4 создаёт иллюзию полутонов из **двух состояний**. Подойдёт для ретроконсольной или e-ink-эстетики. В данных нет размытия и случайного шума; при масштабировании края может сглаживать сам браузер.

### 04 · Тор, который можно скопировать как текст

<p align="center"><a href="assets/printroom/torus.txt"><img src="assets/printroom/ascii.svg" width="960" alt="Изображение наклонённого тора составлено из ASCII-символов разной плотности в 64 колонках и 20 строках."></a></p>

Клик открывает **обычный TXT**, не только SVG. Усредняем блоки яркости и подбираем знак из десяти уровней. Пробелы сохранены; в разных моноширинных шрифтах плотность будет немного отличаться. [Сам SVG](assets/printroom/ascii.svg) · [скопировать текстовый рисунок](assets/printroom/torus.txt).

### 05 · Штриховая гравюра

<p align="center"><a href="assets/printroom/hatch.svg"><img src="assets/printroom/hatch.svg" width="960" alt="Наклонённый тор изображён короткими диагональными штрихами; в тёмных участках добавлены пересекающиеся штрихи."></a></p>

Вместо точек — перо: тёмный участок удлиняет штрих, глубокая тень добавляет второй наклон. В светах гравюра почти растворяется в бумаге. Это тоновая стилизация; направление штрихов не моделирует кривизну поверхности.

### 06 · Контурный отпечаток света

<p align="center"><a href="assets/printroom/isolines.svg"><img src="assets/printroom/isolines.svg" width="960" alt="Девять изолиний яркости образуют контурный рисунок того же тора; вокруг блика появляются дополнительные вложенные линии."></a></p>

Marching squares соединяет точки одинаковой **яркости**, а не высоты. Поэтому линия реагирует и на форму, и на освещение. Получается техническая гравюра без заливки; это не карта глубины и не набор горизонталей реального рельефа.

### Бонус · вообще без картинки

Тот же тор — ниже как настоящий текстовый блок GitHub. Его можно выделить и скопировать; это не SVG с нарисованными буквами. Обычное описание для доступности: **наклонённое кольцо с широким отверстием, светлым верхом и тёмной нижней стороной**.

```text

                           ....::::::::::..
                       ..:...............::--:.
                    .:.... ...:::::::::....:::-=:
                  .:.....:--==========--::...::-==.
                .:....:-==++**#######*+=--:...::-=+.
               :....:-=++*#%%%*==::::==*+-::...:-=++
             .:...::-=+*#%#=:            =-:...:-=+#
            .::..::-=+#%#-               :::..::-=+#=
            -:...:-=+*%+                 ::...:-=+*%.
            -:...:-=+#*                 .:...:-==*##
           :-::..::-=*=               .::...:-=+*#%:
            =-:...::--=             .:.....:-=+*#%-
            ==-::...:::--..    ...:......:-=+*#%#:
             +=-:::................ ..:--=+*#%%+.
             .++=--::::...........::-==++*#%%+.
               :**+===----------===++**#%%#+.
                 :=*#**++++++++***##%%%*=:
                    .-=**%%%%%%%#**=-:

```

**Перепечатать все шесть:** `python3 atlas/samples/printroom/generate.py`. [Генератор](atlas/samples/printroom/generate.py) · [исследование, формулы и советы по переносу](atlas/printroom.md) · [исходные отсчёты PGM](assets/printroom/source.pgm). Всё статично, локально и без скриптов; старые экспонаты остаются на своих местах.

## Качение без GIF · механизмы, которые рисуют

Готовая линия красива, но ещё интереснее увидеть, **как она получается**. В новом зале катящееся колесо ведёт отмеченную точку по траектории. Здесь настоящие соотношения радиусов и скоростей, а не случайно вращающиеся круги. Всё — локальные SVG с CSS, без GIF, видео, JavaScript и внешних сервисов.

При системном уменьшении движения README подставит **отдельный статичный SVG без анимаций**. След уже виден целиком: движущаяся точка объясняет его построение, а не накапливает рисунок. Это не интерактивный физический симулятор. [Исследование, формулы и просмотренные исходники SVG.js / Mathigon](atlas/rolling.md).

### 01 · Пара Туси · круг превращается в прямую

<p align="center"><a href="assets/rolling/tusi.svg"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/rolling/tusi-still.svg"><img src="assets/rolling/tusi.svg" width="960" alt="Малое колесо половинного радиуса катится внутри большого круга; отмеченная точка движется по горизонтальному диаметру."></picture></a></p>

Два круговых движения складываются в прямолинейное: **R:r = 2:1**. Колесо катится внутри опоры, точка на ободе ходит туда и обратно по диаметру. Для математического проекта это может быть живой знак вместо обычного спиннера. [Неподвижный кадр](assets/rolling/tusi-still.svg).

### 02 · Дельтоида · три острые вершины

<p align="center"><a href="assets/rolling/deltoid.svg"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/rolling/deltoid-still.svg"><img src="assets/rolling/deltoid.svg" width="960" alt="Колесо радиуса одной трети опоры катится внутри неё и вычерчивает оранжевую кривую с тремя острыми вершинами."></picture></a></p>

Уменьшаем колесо до **R:r = 3:1** — и та же конструкция рисует трёхвершинную гипоциклоиду. Бирюзовая спица показывает положение точки, а оранжевая линия — весь её след. В конце цикла замыкаются и кривая, и ориентация колеса. [Неподвижный кадр](assets/rolling/deltoid-still.svg).

### 03 · Астроида · рамка из четырёх дуг

<p align="center"><a href="assets/rolling/astroid.svg"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/rolling/astroid-still.svg"><img src="assets/rolling/astroid.svg" width="960" alt="Катящееся внутри круга колесо четвертного радиуса ведёт точку по астроиде с четырьмя вогнутыми сторонами."></picture></a></p>

Ещё один шаг: **R:r = 4:1**. Получается астроида с координатами x = R cos³(t), y = R sin³(t). Её можно использовать как необычную рамку или эмблему; здесь рядом виден сам механизм, который её порождает. [Неподвижный кадр](assets/rolling/astroid-still.svg).

### 04 · Кардиоида · колесо выходит наружу

<p align="center"><a href="assets/rolling/cardioid.svg"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/rolling/cardioid-still.svg"><img src="assets/rolling/cardioid.svg" width="960" alt="Два одинаковых круга касаются снаружи; точка на подвижном круге проходит сердцевидную кардиоиду."></picture></a></p>

Теперь одинаковое колесо катится **снаружи**, а не внутри опоры. Меняется направление локального вращения — и появляется кардиоида с одной острой вершиной. Простое изменение правила даёт совсем другой характер рисунка. [Неподвижный кадр](assets/rolling/cardioid-still.svg).

### 05 · Циклоида · путь точки на колесе

<p align="center"><a href="assets/rolling/cycloid.svg"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/rolling/cycloid-still.svg"><img src="assets/rolling/cycloid.svg" width="960" alt="Колесо катится вправо по горизонтальной опоре, а точка его обода проходит одну арку циклоиды."></picture></a></p>

За один оборот колесо проходит **2πr**, а точка обода поднимается и опускается, рисуя арку. Эта петля **намеренно со сбросом**: закончив арку, колесо возвращается влево; физического разворота или бесшовности здесь нет. [Неподвижный кадр](assets/rolling/cycloid-still.svg).

**Повторить:** `python3 atlas/samples/rolling/generate.py`. [Генератор](atlas/samples/rolling/generate.py) · [кинематика, ограничения, reduced-motion и источники](atlas/rolling.md). Все траектории посчитаны заранее, а CSS задаёт согласованные повороты колеса и его центра. Синий — неподвижная опора, бирюзовый — колесо, оранжевый — след точки. Старые залы ниже сохранены.

## Оптический зал · сначала посмотри, потом проверь

Ещё один приём для README: **маленькая зрительная загадка с проверкой по клику**. Каждая картинка ниже открывает отдельную версию с направляющими. Это обычная ссылка на SVG, не JavaScript и не скрытая игра. [Исследование чужих репозиториев и объяснения](atlas/perception.md).

Эффекты могут ощущаться по-разному — они зависят от масштаба, экрана и индивидуального восприятия. Это демонстрации, **не тест зрения**. Ниже проверяются реальные размеры и цвета фигур, а не то, что обязан увидеть каждый читатель.

### 01 · Два круга среди разных соседей

<p align="center"><a href="assets/perception/ebbinghaus-proof.svg"><img src="assets/perception/ebbinghaus.svg" width="960" alt="Оранжевые круги окружены маленькими и большими тёмными кругами. Сравни их размеры; клик открывает направляющие."></a></p>

Какой оранжевый круг кажется больше? Окружение подталкивает к сравнению, но **оба радиуса равны 28**. Проверка приглушает соседей и проводит общие касательные. Так можно обыграть тему контекста в дизайн-системе. [Проверка](assets/perception/ebbinghaus-proof.svg) · [исходная картинка](assets/perception/ebbinghaus.svg).

### 02 · Наконечники меняют впечатление

<p align="center"><a href="assets/perception/muller-lyer-proof.svg"><img src="assets/perception/muller-lyer.svg" width="960" alt="Два оранжевых отрезка с направленными по-разному наконечниками. По клику открывается проверка положения концов."></a></p>

Сравни только горизонтальные стержни, не размах стрелок. У обоих концы находятся на x=260 и x=780 — **длина 520**. В проверке видны общие вертикальные направляющие. Классическая иллюзия Мюллера — Лайера. [Проверка](assets/perception/muller-lyer-proof.svg) · [исходная картинка](assets/perception/muller-lyer.svg).

### 03 · Стена кафе

<p align="center"><a href="assets/perception/cafe-wall-proof.svg"><img src="assets/perception/cafe-wall.svg" width="960" alt="Чёрно-белые плитки чередуются в сдвинутых рядах, из-за чего горизонтальные швы могут казаться наклонёнными."></a></p>

Кажется, будто кладка слегка заваливается? **Все швы горизонтальны**: в проверке по ним проходят прямые бирюзовые линии. Масштаб особенно влияет на этот эффект — на другом размере впечатление может ослабнуть. [Проверка](assets/perception/cafe-wall-proof.svg) · [исходная картинка](assets/perception/cafe-wall.svg).

### 04 · Прямые на веерном фоне

<p align="center"><a href="assets/perception/hering-proof.svg"><img src="assets/perception/hering.svg" width="960" alt="Две вертикальные оранжевые линии пересекают веер тонких лучей. Нажми, чтобы увидеть прямые без сильного фона."></a></p>

Фон может заставить увидеть изгиб, которого нет. Оранжевые объекты — обычные SVG-отрезки с **постоянной координатой x**, не кривые. Иллюстрация Геринга для проекта о геометрии или визуальном восприятии. [Проверка](assets/perception/hering-proof.svg) · [исходная картинка](assets/perception/hering.svg).

### 05 · Одна краска — два впечатления

<p align="center"><a href="assets/perception/contrast-proof.svg"><img src="assets/perception/contrast.svg" width="960" alt="Два одинаковых серых прямоугольника помещены на тёмный и светлый фон. По клику их соединяет полоса того же серого цвета."></a></p>

У обоих маленьких прямоугольников **одинаковый `fill="#888888"`**. На разных фонах они могут казаться разными по светлоте. Проверка соединяет их серой полосой — полезное напоминание для документации палитры и темы интерфейса. [Проверка](assets/perception/contrast-proof.svg) · [исходная картинка](assets/perception/contrast.svg).

### 06 · Треугольник без контура

<p align="center"><a href="assets/perception/kanizsa-proof.svg"><img src="assets/perception/kanizsa.svg" width="960" alt="Три тёмных диска с вырезанными секторами создают впечатление светлого треугольника; отдельной видимой границы нет."></a></p>

Между дисками может появиться светлый треугольник. Но **его заливка совпадает с бумагой**, а видимого контура в исходнике нет. В проверке добавлен пунктир. Сам многоугольник в SVG есть: он вырезает секторы цветом фона — это не фокус с подменой исходника. [Проверка](assets/perception/kanizsa-proof.svg) · [исходная картинка](assets/perception/kanizsa.svg).

**Перепечатать все загадки и проверки:** `python3 atlas/samples/perception/generate.py`. [Генератор](atlas/samples/perception/generate.py) · [числовые факты JSON](assets/perception/facts.json) · [разбор и рецепт переноса](atlas/perception.md). Все рисунки свои, локальные и неподвижные; никаких чужих фото, токенов и внешних серверов. Старые экспонаты ниже не изменены.

## Не только GIF · три контейнера для одной петли

Анимация в README не обязана быть SVG или видео. Здесь **одни и те же 32 кадра** собственного ролика сохранены как GIF, анимированный PNG и lossless WebP: куб вращается, оранжевый след идёт по орбите. Все три петли по 2,56 секунды; Python нужен только для сборки, не для просмотра.

У APNG и WebP сохранены полупрозрачные края, след и тень. GIF намеренно напечатан на бумажной подложке и переведён в 256 цветов. Поэтому это **демонстрация компромиссов**, не конкурс полностью одинаковых кодирований и не обещание, что один формат всегда меньше другого. [Исследование Pillow/MDN и ограничения](atlas/motion-formats.md).

<table>
<tr><th>GIF · палитра и бумага</th><th>APNG · настоящая альфа</th><th>WebP · lossless и альфа</th></tr>
<tr>
<td><a href="assets/motion-formats/cube.gif"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/motion-formats/poster-matte.png"><img src="assets/motion-formats/cube.gif" width="256" alt="Бирюзовый вращающийся куб с оранжевым следом: GIF на светлой бумажной подложке."></picture></a></td>
<td><a href="assets/motion-formats/cube-apng.png"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/motion-formats/poster.png"><img src="assets/motion-formats/cube-apng.png" width="256" alt="Тот же куб в анимированном PNG: прозрачный фон и полупрозрачный оранжевый след."></picture></a></td>
<td><a href="assets/motion-formats/cube.webp"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/motion-formats/poster.png"><img src="assets/motion-formats/cube.webp" width="256" alt="Те же 32 кадра в lossless animated WebP, с прозрачностью вокруг куба и следа."></picture></a></td>
</tr>
</table>

### Сколько весят именно эти файлы

| Файл | Байты | Кадры | Цикл | Прозрачность |
| --- | ---: | ---: | ---: | --- |
| [GIF](assets/motion-formats/cube.gif) | 133060 | 32 | 2560 мс | Нет, подложка |
| [APNG](assets/motion-formats/cube-apng.png) | 295444 | 32 | 2560 мс | Полный альфа-канал |
| [WebP lossless](assets/motion-formats/cube.webp) | 221300 | 32 | 2560 мс | Полный альфа-канал |

В этой сцене GIF оказался самым компактным — зато с ограниченной палитрой и без полупрозрачности. Это измерение **одного ролика с конкретными настройками**, не общий рейтинг форматов. [CSV с размерами](assets/motion-formats/formats.csv) · [версии кодеков и параметры JSON](assets/motion-formats/formats.json).

### Один блок сам выбирает способ показа

<p align="center"><a href="assets/motion-formats/cube.webp"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/motion-formats/poster.png"><source type="image/webp" srcset="assets/motion-formats/cube.webp"><img src="assets/motion-formats/cube.gif" width="512" alt="Адаптивная петля: неподвижный PNG при уменьшении движения, иначе WebP для поддерживающего браузера или GIF."></picture></a></p>

Сначала проверяется **уменьшение движения**, затем поддержка WebP, а в `img` оставлен GIF. Это выбор по `media`/`type`, не универсальная защита от битой ссылки: при сетевой ошибке выбранного WebP нельзя обещать автоматический переход к GIF. Отдельной кнопки Pause внутри картинки нет. [Неподвижный прозрачный постер](assets/motion-formats/poster.png).

### Весь цикл без автозапуска

<p align="center"><a href="assets/motion-formats/storyboard.png"><img src="assets/motion-formats/storyboard.png" width="960" alt="Неподвижная раскадровка: восемь равномерно выбранных фаз вращения куба и движения оранжевого следа, сетка четыре на два."></a></p>

Это обычный **статичный PNG**, не скрытая анимация по спрайту. Удобно для печати, ревью и тех, кому важнее увидеть фазы, чем смотреть петлю. Во всех трёх анимированных примерах выше тоже есть отдельный PNG-fallback по `prefers-reduced-motion`; прямое открытие файла анимации не отключает его кадры.

**Собрать:** `python3 atlas/samples/motion_formats/generate.py` после установки [Pillow из requirements](atlas/samples/motion_formats/requirements.txt). [Генератор](atlas/samples/motion_formats/generate.py) · [разбор форматов и рецепт переноса](atlas/motion-formats.md). Чужие картинки, модели, шрифты и серверы не используются. Старые залы ниже сохранены.

## Координаты без цифр

<p align="center"><a href="assets/locator/poster.png"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/locator/poster.png">
  <img src="assets/locator/locate.gif" width="960" alt="Маленькое окно движется по бинарному узору и восстанавливает координаты. Три испорченные клетки исправляются; специально выбранные четыре дают неверный принятый ответ. В конце показано окно через склеенные края тора.">
</picture></a></p>

На этом узоре **63×65 клеток** все **4095 ориентированных окон 4×4 различны**. Но уникальность ещё не означает устойчивость к порче. Окна **6×6** образуют код с минимальным расстоянием **7** — любые три перевёрнутых бита позволяют однозначно вернуть координаты.

**[Живой опыт ZIP](assets/locator/bench.zip?raw=true)** · [чистый бинарный PNG](assets/locator/pattern.png) · [карта CSV](assets/locator/pattern.csv) · [все 4095 окон CSV](assets/locator/windows.csv) · [проверяемый сертификат JSON](assets/locator/certificate.json) · [без движения](assets/locator/poster.png) · [контрпример с четырьмя ошибками](assets/locator/outside-guarantee.png).

Распакуй ZIP и открой `bench.html`: двигай окно, переключай клетки, добавь три ошибки, затем попробуй **«Четыре: контрпример»**. Декодер получает только 36 наблюдаемых битов и карту, не истинные координаты. Симулятор отдельно показывает, верен ли ответ. Есть и отказ для окна, которое не близко ни к одному допустимому коду.

Граница честная: при четырёх ошибках возможно **неверное принятие**, а не обязательно предупреждение. Пример: вместо **(9,12)** декодер возвращает **(11,4)** с расстоянием 3 до чужого окна. Это не баг, скрытый анимацией, а предел выбранной гарантии.

[Восемь проектов, построение, доказательство расстояния и ограничения](atlas/locator.md) · [отдельный декодер CSV + TXT](atlas/samples/locator/locate.py) · [аудит узора без генератора](atlas/samples/locator/audit.py). Здесь известны ориентация и клеточная сетка; края математически склеены. **Нет камеры, перспективного распознавания и проверки печати**. Это не полный de Bruijn torus всех 36-битных слов. Всё прежнее в README сохранено.

## Одинаковый спектр, разные карты

<p align="center"><a href="assets/twins/poster.png"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/twins/poster.png">
  <img src="assets/twins/twins.gif" width="960" alt="Две сети с шестнадцатью вершинами имеют одинаковый спектр и тепловой след, но в ладейном графе выделена полная четвёрка, которой нет в графе Shrikhande. Удаление ребра справа нарушает совпадение теплового следа.">
</picture></a></p>

**Одинаковые собственные значения — ещё не одинаковая сеть.** У классической пары «ладейный граф 4×4 / Shrikhande» по 16 вершин, 48 рёбер и по шесть соседей у каждой вершины. Их спектры совпадают **точно**, не только после округления: для `L = D − A` это **0 × 1, 4 × 6, 8 × 9**.

Но слева есть **восемь полных четвёрок K₄**, а справа — **ни одной**. Это проверяемое отличие устройства связей, не эффект разных раскладок. Совпадает и `trace(exp(−tL))` — тепловой след; он не является уникальным паспортом графа.

**[Живой опыт ZIP](assets/twins/bench.zip?raw=true)** · [ладейная матрица CSV](assets/twins/rook.csv) · [Shrikhande CSV](assets/twins/shrikhande.csv) · [все рёбра CSV](assets/twins/edges.csv) · [точные сертификаты JSON](assets/twins/certificates.json) · [тепловые следы CSV](assets/twins/heat-trace.csv) · [без движения](assets/twins/poster.png) · [контроль с удалённым ребром](assets/twins/broken.png).

Распакуй ZIP и открой `bench.html`: меняй время и источник тепла, выдели K₄, запусти проверку всех 1820 четвёрок и **удали одно ребро справа**. После удаления совпадение уже не заявляется: тепловая матрица пересчитывается по новым связям, а не берётся из формулы исходной пары. Готовых кадров и сети приложению не нужно; в README работает только GIF/постер.

[Восемь проектов, целочисленное доказательство и границы опыта](atlas/twins.md) · [самостоятельная проверка CSV без зависимостей](atlas/samples/twins/certify.py) · [тепловой расчёт](atlas/samples/twins/heat.py). Это известные математические графы и собственная реализация опыта, **не новое открытие, не два физических барабана и не запись звука**. Раскладка декоративная, длины линий не задают проводимость. Всё прежнее в галерее сохранено.

## Одинаковый цвет, разный свет

<p align="center"><a href="assets/metamer/poster.png"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/metamer/poster.png">
  <img src="assets/metamer/illuminants.gif" width="960" alt="Два разных спектра отражения выглядят одинаково серыми под дневным D65. При смене источника на A образцы справа расходятся на розоватый и зеленоватый; графики отражения не меняются. Открыть неподвижное сравнение.">
</picture></a></p>

**Один RGB не определяет спектр материала.** Эти две искусственные поверхности под D65 дают одинаковые XYZ для стандартного наблюдателя CIE 1931 2° — не просто похожие округлённые пиксели. Меняется свет, материалы остаются прежними, и совпадение исчезает. Это метамерия в дискретной спектральной модели.

**[Живой опыт ZIP](assets/metamer/bench.zip?raw=true)** · [спектры и таблицы CSV](assets/metamer/spectra.csv) · [202 измерения CSV](assets/metamer/measurements.csv) · [без движения](assets/metamer/poster.png) · [совпадение под D65](assets/metamer/daylight.png).

Распакуй ZIP, открой `bench.html` и меняй смесь D65/A. Можно отключить **Bradford-адаптацию**, чтобы увидеть общий цветовой сдвиг освещения. Расчёт идёт из спектров через XYZ в sRGB, без готовых RGB-кадров и сети. В README — GIF/постер; приложение открывается отдельно.

Контроль: при D65 оба образца — **188,188,188**; при A после адаптации — **218,172,196** и **148,202,178**, **ΔE76 ≈ 44,98**. На 101 проверенной смеси с адаптацией оба внутри sRGB gamut: расхождение не создано обрезкой каналов. Это метрика модели, не измерение зрения человека и не ΔE2000.

[Восемь проектов, формулы, происхождение таблиц и ограничения](atlas/metamer.md) · [расчёт из одного CSV](atlas/samples/metamer/measure.py) · [собственный спектральный расчёт](atlas/samples/metamer/model.py). Экран показывает рассчитанные цвета, **не сами спектры**. Нет настоящих пигментов, рецепта печати и проверки на физическом мониторе; численное совпадение относится к выбранной сетке и наблюдателю. Всё прежнее в галерее сохранено.

## Маяк из осколков

<p align="center"><a href="assets/shards/poster.png"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/shards/poster.png">
  <img src="assets/shards/recover.gif" width="960" alt="Из десяти кодированных фрагментов постепенно исчезают четыре, но маяк восстанавливается точно. С пятью фрагментами декодер отказывается угадывать. Другой набор из шести снова возвращает картинку.">
</picture></a></p>

Картинка разобрана не на видимые кусочки, а на **десять блоков кода стираний**. Любые шесть возвращают **тот же PNG, байт в байт** — даже если потеряны четыре исходных data-блока и остались все четыре parity. Это не дорисовка, не нейросеть и не готовая картинка, спрятанная в декодере.

**[Живой опыт ZIP](assets/shards/bench.zip?raw=true)** · [все десять фрагментов ZIP](assets/shards/fragments.zip?raw=true) · [каждый фрагмент отдельно](assets/shards/fragments.md) · [210 успешных восстановлений CSV](assets/shards/recoveries.csv) · [постер без движения](assets/shards/poster.png) · [отказ с пятью](assets/shards/insufficient.png) · [исходный PNG для проверки](assets/shards/source.png).

Распакуй живой опыт и открой `bench.html`: выключай фрагменты, оставь шесть, испорти байт и скачай восстановленный файл. Внутри — только кодированные блоки, метаданные и собственная арифметика **GF(256)**. Для восстановления из JSON есть отдельный декодер без сторонних библиотек; исходный PNG ему не нужен.

Проверены **все 210 сочетаний «шесть из десяти»** в Python и браузере. С пятью код не гарантирует восстановление произвольного файла, поэтому отказывает. Порча байта обнаруживается контрольной суммой: повреждённый фрагмент нужно исключить вручную. Это **не исправление неизвестных ошибок, не шифрование и не secret sharing**; SHA-256 рядом с данными не заменяет цифровую подпись.

[Восемь исследованных проектов, математика, цена избыточности и границы](atlas/shards.md) · [самостоятельный декодер](atlas/samples/shards/codec.py) · [генератор маяка и фрагментов](atlas/samples/shards/generate.py). В README работает GIF/постер, локальное приложение запускается отдельно. Всё прежнее в галерее сохранено.

## Волна задом наперёд

<p align="center"><a href="assets/echo/proof.png"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/echo/poster.png">
  <img src="assets/echo/return.gif" width="960" alt="Волновой импульс расходится между препятствиями. После смены знака всех скоростей слева волна вновь собирается в исходную точку; справа контроль без разворота остаётся рассеянным. Открыть неподвижное сравнение.">
</picture></a></p>

Импульс рассыпается на отражения, но затем **находит дорогу обратно через те же препятствия**. Это не GIF, прокрученный в обратную сторону: на середине опыта сохраняем смещения, меняем знак скоростей **во всём поле** и снова решаем волновое уравнение вперёд.

[Без движения](assets/echo/poster.png) · [исходник и три стадии опыта](assets/echo/proof.png) · [численный checkpoint](assets/echo/checkpoint.npz) · [пошаговые измерения CSV](assets/echo/trace.csv) · **[живой опыт ZIP](assets/echo/bench.zip?raw=true)**.

Распакуй ZIP и открой `bench.html`: пройди до рассеянного поля, выбери **`v → −v`**, **`v → 0`** или «оставить v» и посчитай дальше. Внутри — собственный интегратор, а не видео и не набор готовых кадров. Нет автопроигрывания и сетевых запросов; в README — только анимация/постер и ссылки.

**Одна картинка — ещё не полное состояние волны.** При обращении скоростей относительная L2-ошибка возврата здесь около **1,4 × 10⁻¹⁵**; если скорости стереть — **0,6709**, если не трогать — **1,3419**. При обнулении остаётся частичная фокусировка: линейная модель сохраняет смесь прямой и обратной волн, а не «полностью забывает» импульс.

[Восемь проектов, формулы, контроль энергии и ограничения](atlas/echo.md) · [интегратор без истории кадров](atlas/samples/echo/wave_local.py) · [продолжить расчёт только из checkpoint](atlas/samples/echo/resume.py). Это идеальная бездиссипативная решётка с полным управлением состоянием, **не физическое обращение времени, не запись звука и не зеркало из одних граничных датчиков**. Все прежние экспонаты сохранены.

## Предмет из одних теней

<p align="center"><a href="assets/tomograph/proof.png"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/tomograph/poster.png">
  <img src="assets/tomograph/recover.gif" width="960" alt="Слева заполняется синограмма синтетических проекций, справа из полос постепенно восстанавливается сечение круглой детали с тремя отверстиями. Открыть сравнение с исходником и дефектами реконструкции.">
</picture></a></p>

Реконструктору не дали рисунок детали — **только 120 наборов линейных измерений по 256 отсчётов**. Несколько проекций дают полосатую догадку, полный набор с ramp-фильтром собирает сечение с отверстиями. Это своя вычислительная томография на синтетических данных, **без рентгена, медицинских снимков и нейросети**.

[Измерения CSV](assets/tomograph/projections.csv) · [реконструкция PNG](assets/tomograph/reconstruction.png) · [сравнить исходник, размытие и неполные углы](assets/tomograph/proof.png) · [без движения](assets/tomograph/poster.png) · **[живой реконструктор ZIP](assets/tomograph/bench.zip?raw=true)**.

Распакуй ZIP и открой `bench.html`: выбери число проекций и выключи ramp-фильтр. Внутри — только измерения, собственные FFT и обратная проекция; геометрии исходной детали и готовых кадров там нет. В README работает анимация/постер, не приложение.

Контрольный опыт: **8 проекций ≠ 120**, а 60 углов только из первой половины диапазона не заменяют 60 углов со всего диапазона. На опубликованной детали относительная L2-ошибка FBP — **0,1003**, у восьми проекций — **0,5534**. Метрика рассчитана по массивам до обрезки яркости; это не процент диагностической точности. Без фильтра масштаб показа другой и явно подписан.

[Восемь исследованных проектов, формулы, ошибки и границы модели](atlas/tomograph.md) · [отдельный CSV-реконструктор](atlas/samples/tomograph/reconstruct.py) · [генератор измерений](atlas/samples/tomograph/generate.py). Нет реального сканирования, шума детектора, рассеяния и клинического применения. Всё прежнее в галерее сохранено.

## Одна галактика · две дуги · одно кольцо

<p align="center"><a href="assets/lens/ring.png"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/lens/poster.png">
  <img src="assets/lens/crossing.gif" width="960" alt="Слева одна процедурная спиральная галактика проходит за осью линзы. Справа её изображение разделяется на две дуги, а при точном совмещении образует кольцо Эйнштейна. Открыть неподвижный рассчитанный кадр.">
</picture></a></p>

Справа не нарисованы отдельные дуги. **Каждый пиксель послан обратно в одну и ту же плоскость источника** по уравнению тонкой точечной линзы: `β = θ − θ_E² θ / |θ|²`. Одна галактика даёт два изображения; на оси её яркое ядро растягивается в кольцо Эйнштейна.

[Кадр без движения](assets/lens/poster.png) · [исходная сцена](assets/lens/source.png) · [рассчитанное кольцо](assets/lens/ring.png) · [положения двух изображений CSV](assets/lens/images.csv) · **[живой локальный опыт ZIP](assets/lens/bench.zip?raw=true)**.

Распакуй ZIP, открой `bench.html`: двигай галактику и меняй **радиус Эйнштейна**. Это новый расчёт пикселей при каждом изменении, не выбор готового кадра. Поставь радиус в **0** — наблюдаемая картинка станет точно такой же, как источник. В README приложение не запускается; готовые PNG/GIF работают без него.

**Не симуляция чёрной дыры:** здесь одна тонкая линзовая плоскость и точечная масса, без горизонта событий, аккреционного диска, задержек и интегрирования релятивистских геодезических. Тёмная середина не означает «тень чёрной дыры». Галактика, звёзды и палитра свои, синтетические; единицы условные, масса и расстояния не измерены.

[Восемь исследованных проектов, формулы и границы модели](atlas/lens.md) · [генератор](atlas/samples/lens/generate.py) · [параметры JSON](assets/lens/facts.json). При `β = 0,55` два положения — примерно `+1,312123` и `−0,762123`; обратное отображение обоих возвращает один и тот же источник. Старые экспонаты сохранены.

## Два листа — один кораблик

<p align="center"><a href="assets/veil/proof.png"><img src="assets/veil/separated.png" width="960" alt="Два самостоятельных шумовых листа A и B. В каждом блоке 2×2 у обоих ровно два чёрных субпикселя. Нажми, чтобы увидеть результат совмещения — бумажный кораблик."></a></p>

На каждом листе — шум. Совмести **два прозрачных PNG** — появится бумажный кораблик. Это визуальная криптография **2 из 2**: для светлого пикселя узоры совпадают, для тёмного дополняют друг друга. Обычное наложение чёрной краски, **без XOR, полупрозрачного подмешивания оригинала и декодирующего сервера**.

**[Совместить и раскрыть рисунок →](assets/veil/proof.png)** · [прозрачный лист A](assets/veil/sheet-a.png?raw=true) · [прозрачный лист B](assets/veil/sheet-b.png?raw=true) · [два печатных листа A4 PDF](assets/veil/sheets-a4.pdf) · [локальный стол совмещения ZIP](assets/veil/bench.zip?raw=true).

У каждого листа **ровно 50 % чёрного в каждом блоке 2×2**. После совмещения фон остаётся на 50 %, а кораблик становится на 100 % чёрным. Отдельный декодер читает только готовое наложение и восстанавливает **все 12 288 пикселей без ошибок** — не берёт оригинал из соседнего файла.

В ZIP можно двигать второй лист ползунком и переключать A / B / A+B. Для печати: **100 %**, контрольная линейка 50 мм; поле 128 × 96 мм, четыре совмещаемых креста. Нужна прозрачная плёнка, подходящая именно твоему принтеру, и белая подложка. Печать в материале не испытывалась; обычная непрозрачная бумага не заменяет прозрачный слой.

**Это не инструмент хранения секретов:** оба листа, исходник и детерминированный seed опубликованы. С публичным seed даже один лист B можно раскрыть, восстановив A. Здесь показан механизм; настоящая секретность требует свежей независимой случайности и правильного обращения с долями.

[Разбор схемы, ограничения и семь исследованных проектов](atlas/veil.md) · [генератор и PNG-декодер](atlas/samples/veil/generate.py). В README — только картинки и ссылки; стол работает отдельно после распаковки ZIP, без сети и установки Python.

## Пиксельный код · этот PNG печатает GIT

<p align="center"><a href="assets/pixelcode/program-24x.png"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/pixelcode/poster.png">
  <img src="assets/pixelcode/execution.gif" width="960" alt="Трасса исполнения цветной Piet-программы: подсветка блока, текущая команда, стек и вывод. Цветные области вычисляют числа 71, 73, 84 и печатают GIT. Открыть увеличенный исходный PNG без подписей.">
</picture></a></p>

Не QR-код и не схема поверх исходника: **сами цветные пиксели — программа на языке Piet**. Переход цвета задаёт команду, площадь блока — число для `push`, чёрное поле — стену. Лента вычисляет `7 × 10 + 1`, `8 × 9 + 1` и `7 × 12`, затем печатает соответствующие символы: **`GIT`**.

[Настоящий исходник — PNG 22 × 14](assets/pixelcode/program.png?raw=true) · [тот же код крупнее, codel = 24 px](assets/pixelcode/program-24x.png) · [трасса CSV](assets/pixelcode/trace.csv) · [без движения](assets/pixelcode/poster.png).

В конце — не таймер анимации, а настоящая остановка: у квадратного блока все **восемь выходов DP/CC заблокированы**. PNG проверен и своим учебным исполнителем, и независимым интерпретатором из исследованного проекта: оба выводят `GIT` и завершаются. GIF построен по реальной трассе; обводки и подписи есть только в превью, не в исходном коде.

Запустить после установки [Pillow](atlas/samples/pixelcode/requirements.txt): `python3 atlas/samples/pixelcode/runner.py assets/pixelcode/program.png`. Учебный runner поддерживает только шесть нужных здесь команд, **не весь Piet**. В GitHub картинка сама не исполняется: для запуска нужен отдельный интерпретатор. JPEG, сглаживание и произвольное изменение палитры могут сломать программу.

[Восемь исследованных проектов, устройство ловушки и независимая проверка](atlas/pixelcode.md) · [генератор](atlas/samples/pixelcode/generate.py) · [исполнитель](atlas/samples/pixelcode/runner.py). Чужие программы и рисунки не переносились; код картинки и трассировка свои.

## Скрытый рельеф · объём из одной неподвижной картинки

<p align="center"><a href="assets/stereogram/proof.png"><img src="assets/stereogram/stereogram.png" width="960" alt="Цветная случайно-точечная автостереограмма. В ней закодированы выпуклое кольцо и маленький спутник справа сверху. Нажми, чтобы увидеть карту глубины и независимое восстановление."></a></p>

Это **один статичный PNG**, не GIF, не 3D-просмотрщик и не смена картинки при наведении. При параллельном сведении — словно смотришь немного за экран — узор может раскрыться в **объёмное кольцо с маленьким спутником**. Если картинка ужалась, [открой оригинал](assets/stereogram/stereogram.png); мелкие экраны и интерполяция могут мешать.

Не нужно добиваться эффекта силой. При дискомфорте прекрати просмотр; если объёма не видно, это не ошибка и не проверка зрения. **[Раскрыть форму без стереозрения →](assets/stereogram/proof.png)**

Чтобы не выдавать случайный шум за эффект, здесь есть проверка: отдельный декодер получает **только готовый PNG** и ищет горизонтальные соответствия. Он восстанавливает кольцо и спутник без исходной карты и без знания случайного зерна. В центральной проверяемой области совпадение масок по IoU — **0,962**; это численная проверка этого файла, не обещание, что каждый человек увидит объём.

[Стол соответствий ZIP](assets/stereogram/bench.zip?raw=true) · [исходная карта глубины](assets/stereogram/depth.png) · [восстановлено только из PNG](assets/stereogram/recovered.png) · [семь исследованных проектов и устройство эффекта](atlas/stereogram.md).

Распакуй ZIP и открой `bench.html`: ползунок выделяет пару равных пикселей в средней строке, кнопка раскрывает исходную карту. Это отдельная локальная страница без сети, а не JavaScript внутри README. Важная информация об экспонате остаётся обычным текстом; стереозрение не требуется.

## Нитяная луна · картинка, которую можно намотать

<p align="center"><a href="assets/threadmoon/route.csv"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/threadmoon/moon.png">
  <img src="assets/threadmoon/winding.gif" width="640" alt="Одна непрерывная нить между гвоздиками постепенно собирает полумесяц. Это вычисленная намотка, а не фотография. Открыть маршрут CSV.">
</picture></a></p>

**144 гвоздика, 459 переходов, ни одного разрыва нити.** Луна появляется из перекрывающихся прямых отрезков: каждый новый ход действительно уменьшает ошибку относительно собственного рисунка-цели. Финальная картинка восстановлена из опубликованного маршрута, без наложения силуэта сверху.

[Маршрут намотки CSV](assets/threadmoon/route.csv) · [шаблон гвоздиков A4 PDF](assets/threadmoon/pins-a4.pdf) · [луна без движения PNG](assets/threadmoon/moon.png) · [скачать локальный счётчик шагов HTML](assets/threadmoon/counter.html?raw=true).

На бумаге: окружность **Ø 160 мм**, `000` сверху, нумерация по часовой стрелке. Печатай PDF в масштабе **100 %** и проверь отрезок 50 мм. Идеальные хорды требуют около **65,37 м** нити — **без** обхватов гвоздиков, узлов и запаса. Это плотная разметка с шагом около 3,49 мм; нужны подходящие тонкие гвоздики и прочное основание. Изготовление в материале не испытывалось, реальная нить не обязана выглядеть как растровая модель.

Скачанный HTML открывается отдельно от GitHub: «Назад», «Дальше» и ползунок помогают не потерять текущий переход. В README он **не исполняется**. Нет сети, токенов и автопроигрывания; автосохранения тоже нет — номер шага перед закрытием запиши сам.

[Как устроено + восемь исследованных string-art проектов](atlas/threadmoon.md) · [свой генератор](atlas/samples/threadmoon/generate.py) · [числовая проверка и полный маршрут JSON](assets/threadmoon/facts.json). Новый тематический обзор: восемь README, два выбранных исходных файла, закреплённые источники; это не полный аудит чужих проектов. Их код, фотографии и маршруты не копировались.

## Станция «Палимпсест» · теперь по README можно ходить

Вместо ещё одной анимации — **маленький иллюстрированный квест без игрового движка**. Девять комнат, два предмета, маяк, который нужно зажечь. Кликаешь направление — открывается следующая обычная Markdown-страница. Инвентарь уже закодирован в её имени.

<p align="center"><a href="atlas/wayfinder/r00-i0.md"><img src="assets/wayfinder/room00.svg" width="960" alt="Изометрический док станции Палимпсест: ящики, письмо и освещённые окна. Нажми на картинку, чтобы войти в гипертекстовый квест."></a></p>

**[Войти через док →](atlas/wayfinder/r00-i0.md)** · [Правила без спойлеров](atlas/wayfinder/README.md)

Найди **латунный ключ в мастерской** и **линзу в обсерватории**, затем доберись до маяка. Предметы подбираются при входе, а переходы подписаны текстом под картинкой. Сам рисунок комнаты не содержит отдельных кликабельных дверей.

| Что выглядит как игра | Что происходит на самом деле |
| --- | --- |
| Девять комнат и инвентарь | 32 заранее рассчитанных достижимых состояния |
| Ход по направлению | Обычная ссылка на другой `.md`, без запроса к игровому серверу |
| Сохранение позиции | Закладка или ссылка на текущую страницу; Back откатывает ход |
| Личная партия | Ничего не меняется у других посетителей и не записывается в репозиторий |

**Нет JavaScript, сервера, Issues, токенов, workflow, cookie и общего состояния игроков.** На публичном GitHub для переходов не нужен вход в аккаунт. Все страницы и финал открыты: можно подсмотреть или открыть победу напрямую — это не защищённое соревнование. Названия, действия и инвентарь доступны текстом, поэтому картинки для прохождения необязательны.

### Откуда взялась идея · экспедиция по 102 GitHub

В этот раз первичный обзор охватил **102 уникальных репозитория**, а не очередные три генератора бейджей. Для восьми дополнительно посмотрены девять конкретных файлов исходников/workflow. Это обзор README и выбранных механизмов, **не полный аудит 102 кодовых баз**. [Весь реестр с Git blob SHA и уровнями просмотра](atlas/samples/expedition/survey.csv) · [методика и закреплённые исходники](atlas/samples/expedition/sources.json).

| Необычная находка | Почему не просто скопировать |
| --- | --- |
| [Крестики-нолики kylepls](https://github.com/kylepls/kylepls) — дерево игры заранее записано в Markdown | Один огромный документ и якоря заменили маленькими отдельными страницами своего квеста |
| [Royal Game of Ur](https://github.com/rossjrw/rossjrw) и [Connect Four](https://github.com/JonathanGin52/JonathanGin52) — коллективные партии | Ходы оформляются через Issues; у нашего одиночного квеста нет таких побочных эффектов |
| [Pokémon в профиле HFO4](https://github.com/HFO4/HFO4) | Кнопки обращаются к внешнему сервису; это не эмулятор внутри Markdown, чужие спрайты не переносим |
| [Nagare](https://github.com/monex00/nagare) — вклад как река туши с рыбами кои | Красивый язык данных, но требует объяснять, что именно означает каждый поток и размер |
| [vaaski](https://github.com/vaaski/vaaski) — профиль почти из одного космического SVG | Интересна композиция без стены карточек; SMIL и доступность нужно проверять отдельно |
| [ASCII Magic Art](https://github.com/kailashsr38/ascii-magic-art) — сценическая текстовая графика | Библиотечный runtime не запускается сам внутри README: нужен экспорт или приложение |

[Подробный разбор экспедиции, ещё находки и архитектура квеста](atlas/expedition.md). Код, комнаты и рисунки станции свои; чужие игровые движки, графика и профили не переносились. Внешние игры не запускались, ходы и Issues при исследовании не отправлялись.

**Перепечатать станцию:** `python3 atlas/samples/expedition/generate.py`. [Генератор](atlas/samples/expedition/generate.py) использует только стандартную библиотеку Python и не редактирует корневой README. Такой же приём годится для ветвящегося комикса, экскурсии по проекту или учебника с выбором пути. Старые залы ниже сохранены.

## Две карты

### Маршрут по точкам · GeoJSON

Две метки обозначают концы ломаной, между ними ещё два отсчёта. Координаты учебные.

<p><a href="assets/survey.geojson"><img src="assets/survey.svg" width="560" alt="Профиль от A до B через два промежуточных отсчёта. Открыть карту GeoJSON."></a></p>

[Приблизить маршрут в отдельном GeoJSON](assets/survey.geojson) · [рисунок маршрута](assets/survey.svg)

### Два листа с общей границей · TopoJSON

На рисунке пунктиром отмечен стык участков. В TopoJSON общая дуга записана один раз: западный лист проходит её в одну сторону, восточный — в обратную.

<p><a href="assets/sheets.topojson"><img src="assets/sheets.svg" width="560" alt="Западный и восточный листы с общей границей. Открыть карту TopoJSON."></a></p>

[Рассмотреть участки в отдельном TopoJSON](assets/sheets.topojson) · [рисунок границы](assets/sheets.svg)

## Графики из данных

### Что весит больше: модель или её обложка?

STL кристалла занимает **1,2 КиБ**. У печатного листа три версии: SVG — **2,8 КиБ**, PDF — **41,6 КиБ**, PNG — **53,8 КиБ**. Это размеры файлов выставки.

<p><a href="assets/mermaid/file-sizes.png"><img src="assets/mermaid/file-sizes.png" width="560" alt="Размеры в КиБ: STL — 1,2, SVG — 2,8, PDF — 41,6, PNG — 53,8."></a></p>

### Куда ушли эскизы? · Диаграмма Санкея

Из 12 эскизов четыре ушли в архив, восемь — на цветопробу. Из них пять отправили в печать, три — на экран. Теперь число задаёт толщину потока, а не высоту столбца.

<p><a href="assets/mermaid/sketch-flow.png"><img src="assets/mermaid/sketch-flow.png" width="520" alt="12 эскизов: 4 в архив, 8 на цветопробу; затем 5 в печать и 3 на экран."></a></p>

## Схемы Mermaid

Схемы уже отрисованы: каждая открывается как отдельный PNG. Движок Mermaid при чтении страницы не запускается.

**Цветопроба.** Проследи путь от эскиза до тиража. Какое решение возвращает работу на предыдущий этап?

<p><a href="assets/mermaid/edition.png"><img src="assets/mermaid/edition.png" width="210" alt="Эскиз → цветопроба → тираж. При правке цвета стрелка возвращает к эскизу."></a></p>

**Доли.** Из десяти частей макета шесть отведены бумаге, три — чернилам, одна — акценту.

<p><a href="assets/mermaid/ink-share.png"><img src="assets/mermaid/ink-share.png" width="510" alt="В макете 60 % бумаги, 30 % чернил и 10 % акцента."></a></p>

**Сроки.** Эскиз, цветопроба и печать занимают разное время; каждая работа начинается после предыдущей.

<p><a href="assets/mermaid/schedule.png"><img src="assets/mermaid/schedule.png" width="650" alt="Эскиз занимает два дня, цветопроба — один, печать — ещё два."></a></p>

**Архитектура.** Для презентации два пути — подготовка 3D и сборка слайдов — сходятся в одном файле.

<p><a href="assets/mermaid/presentation.png"><img src="assets/mermaid/presentation.png" width="440" alt="Из запроса агент запускает Blender и сборку слайдов; GLB, PNG и черновой PPTX объединяются через OpenXML."></a></p>

**Диалог сервисов.** Здесь важны не размеры и не доли, а порядок запроса, записи и ответа.

<p><a href="assets/mermaid/task-sequence.png"><img src="assets/mermaid/task-sequence.png" width="620" alt="Клиент отправляет POST, API сохраняет задачу и возвращает созданный идентификатор."></a></p>

## Палитра Markdown

### Бейджи и иконки

Пять стилей одной плашки: плоская, квадратная, крупная, объёмная и социальная. Ниже две кнопки открывают файлы работ.

![flat](https://img.shields.io/badge/Style-flat-007EC6?style=flat&logo=github&logoColor=white) ![flat-square](https://img.shields.io/badge/Style-flat--square-EA7600?style=flat-square&logo=blender&logoColor=white) ![for-the-badge](https://img.shields.io/badge/Style-for--the--badge-8B5CF6?style=for-the-badge&logo=rocket&logoColor=white) ![plastic](https://img.shields.io/badge/Style-plastic-16A34A?style=plastic&logo=nodedotjs&logoColor=white) ![social](https://img.shields.io/github/stars/overbaffe1/MyWorkAiBrain?style=social)

[![Посмотреть кейс](https://img.shields.io/badge/Смотреть-Кейс-8463A2?style=for-the-badge)](assets/crystal-wipe.gif) [![Посмотреть карту](https://img.shields.io/badge/Смотреть-Отпечаток-497461?style=for-the-badge)](assets/repo-fingerprint.svg)

**Примеры технологических меток**, не перечень зависимостей gitEdit:

![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=flat-square&logo=python&logoColor=white) ![TypeScript](https://img.shields.io/badge/TypeScript-5.x-3178C6?style=flat-square&logo=typescript&logoColor=white) ![JavaScript](https://img.shields.io/badge/JavaScript-ES2023-F7DF1E?style=flat-square&logo=javascript&logoColor=black) ![Node.js](https://img.shields.io/badge/Node.js-20%20LTS-339933?style=flat-square&logo=nodedotjs&logoColor=white) ![React](https://img.shields.io/badge/React-19-20232A?style=flat-square&logo=react&logoColor=61DAFB) ![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white) ![C++](https://img.shields.io/badge/C%2B%2B-20-00599C?style=flat-square&logo=cplusplus&logoColor=white) ![Rust](https://img.shields.io/badge/Rust-000000?style=flat-square&logo=rust&logoColor=white) ![Go](https://img.shields.io/badge/Go-00ADD8?style=flat-square&logo=go&logoColor=white) ![Docker](https://img.shields.io/badge/Docker-Ready-2496ED?style=flat-square&logo=docker&logoColor=white) ![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white) ![Blender](https://img.shields.io/badge/Blender-bpy-EA7600?style=flat-square&logo=blender&logoColor=white) ![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?style=flat-square&logo=pytorch&logoColor=white) ![Linux](https://img.shields.io/badge/Linux-FCC624?style=flat-square&logo=linux&logoColor=black) ![License MIT](https://img.shields.io/badge/License-MIT-22C55E?style=flat-square)

**Живые счётчики gitEdit** — последнее обновление, размер и звёзды. Этот ряд, плашки и плитки стека загружаются с внешних сервисов; для просмотра города и кейсов эти сервисы не нужны.

![Последнее обновление](https://img.shields.io/github/last-commit/overbaffe1/gitEdit?style=flat-square&color=8B5CF6&label=Updated)
![Размер репозитория](https://img.shields.io/github/repo-size/overbaffe1/gitEdit?style=flat-square&color=0284C7&label=Size)
![Звёзды](https://img.shields.io/github/stars/overbaffe1/gitEdit?style=flat-square&color=EAB308)

**Python / 3D:**

![AI Stack](https://skillicons.dev/icons?i=py,pytorch,tensorflow,opencv,blender,fastapi,docker,linux&theme=dark)

**Fullstack / DevOps:**

![Web Stack](https://skillicons.dev/icons?i=ts,js,nodejs,react,nextjs,tailwind,postgres,redis,nginx,git,github,githubactions&theme=dark&perline=12)

### Пять видов оповещений

> [!NOTE]
> **Заметка (`[!NOTE]`):** Полезный контекст или справочная деталь, на которую стоит обратить внимание.

> [!TIP]
> **Совет (`[!TIP]`):** Лайфхак, ускоряющий работу — например, запуск в быстром режиме `FAST=1`.

> [!IMPORTANT]
> **Важно (`[!IMPORTANT]`):** Ключевое требование, без которого проект не запустится как задумано.

> [!WARNING]
> **Внимание (`[!WARNING]`):** Потенциальный подводный камень или ограничение совместимости.

> [!CAUTION]
> **Опасно (`[!CAUTION]`):** Действие может удалить данные или сломать сборку.

### Вёрстка и текст

<a href="assets/relief-riso.svg"><img align="right" width="36%" src="assets/relief-riso.svg" alt="Оттиск прижат к правому краю; абзац обтекает его слева"></a>

Подпись обтекает оттиск. При узком экране рисунок занимает чуть больше трети строки, а не вытесняет текст целиком.

<br clear="right">

<ruby>色見本<rp> (</rp><rt>いろみほん</rt><rp>)</rp></ruby> — «образец цвета»: чтение набрано над иероглифами. Нижний и верхний индексы тоже остаются текстом: H<sub>2</sub>O и м<sup>2</sup>.

Для кристалла с $V=6$ вершинами, $E=12$ рёбрами и $F=8$ гранями формула Эйлера выглядит так:

```math
V - E + F = 6 - 12 + 8 = 2
```

```diff
- Показать только название проекта.
+ Показать работу, а название оставить в подписи.
```

- [x] Кейс понятен по неподвижному кадру.
- [ ] Подставить собственную работу при копировании.

<details open>
<summary>Проверить раскрытие с клавиатуры</summary>

На заголовок можно перейти клавишей <kbd>Tab</kbd>, раскрыть или закрыть его — <kbd>Enter</kbd> или <kbd>Пробел</kbd>. Галочки выше — состояние документа, а не голосование.

</details>

## Где заканчивается README

В README кристалл движется в записанной кинопетле. Свой JavaScript и WebGL GitHub сюда не встраивает: свободное вращение и управление клипами работают в студии по ссылке. Чтобы повернуть STL или приблизить карту, открой файл экспоната. В README остаются их рисунки; у видео по-прежнему есть кнопка Play. У GIF нет ручной перемотки, а у нашего сравнения нет перетаскиваемой ручки. Переключатель автозапуска GIF в GitHub и системное уменьшение движения — разные настройки. Если система просит меньше движения, «Север» останется неподвижным. Поиск по CSV и просмотр самого PDF работают в просмотрщиках файлов; для своего JavaScript или игры с сохранением ходов нужен другой интерфейс.

---

## Исходники README

[Весь Markdown одним файлом (Raw)](https://github.com/overbaffe1/gitEdit/raw/refs/heads/main/README.md) · [Код с номерами строк](https://github.com/overbaffe1/gitEdit/blob/main/README.md?plain=1) · [Скачать README со всеми картинками (ZIP)](https://github.com/overbaffe1/gitEdit/archive/refs/heads/main.zip)

### Собрать триптих из трёх кадров

**[Шаблон с триптихом](templates/EXHIBITION-README-TEMPLATE.md)** начинается с трёх соседних JPG. Ниже — три работы и их файлы. Возьми каталог `assets/night-shift/` из ZIP выше. У шаблона в `templates/` ссылки начинаются с `../assets/`; когда кладёшь его в корень своего репозитория, замени этот префикс на `assets/`.

| Что переносить в своё портфолио | Мастера и материалы | Разобранный пример |
|---|---|---|
| **Три кадра встык.** У фрагментов общая высота и одна линия стола: даже на узком экране они читаются как одна иллюстрация. | [Цельная иллюстрация](assets/night-shift/bench-master.jpg) · [нарезка и билеты](atlas/samples/night_shift/bench.py). Иллюстрация мастерской сгенерирована для gitEdit; это воображаемый интерьер, не фотография приборов. | В портфолио-комнате **pixel** [1](https://github.com/ayush6447/pixel) предмет открывает панель веб-приложения. Здесь не нужны карта кликов, JavaScript или кликабельные элементы внутри SVG. |
| **Объект → инструкция.** Для объёмной работы покажи способ сборки, а не только красивый ракурс. | [STL](assets/crystal.stl) · [кинопетля](assets/night-shift/fold.gif) · [два неподвижных положения](assets/night-shift/fold-still.png) · [выкройка А4](assets/night-shift/crystal-net.svg) · [разворачивание по рёбрам](atlas/samples/night_shift/crystal.py). Для печати открой скачанный SVG, выбери альбомный A4 и 100 %, проверь линейку. | **Papercraft lab** [3](https://github.com/sderosiaux/papercraft-lab) показывает переход от меша к бумаге, парные номера и клапаны. Здесь своя развёртка восьми граней, без Blender. |
| **Данные → материальный носитель.** Вместо счётчика дай читателю расшифровать одну разницу. | [112 дней CSV](atlas/samples/snake-weeks.csv) · [лента](assets/night-shift/weeks-tape.svg) · [раскладка для телефона](assets/night-shift/weeks-tape-compact.svg) · [ключ](assets/night-shift/weeks-key.svg) · [набор ленты](atlas/samples/night_shift/tape.py). | Снимки настоящей ленты и объяснение отверстий подачи — **ICL CES** [2](https://iclces.uk/articles/reading_punched_paper_tape.html). Наши шесть весов — собственный код для чисел 0–63, не историческая лента ASCII. |
| **Движение → оптическая игрушка.** Из четырёх силуэтов собери один полосатый отпечаток. | [Проектор](assets/night-shift/moth-projector.svg) · [стоп-кадр](assets/night-shift/moth-still.svg) · [четыре позы](assets/night-shift/moth-poses.svg) · [бумага](assets/night-shift/moth-paper.svg) и [решётка](assets/night-shift/moth-grille.svg) · [генератор](atlas/samples/night_shift/projector.py). Печатай пару **120 × 72 мм** в одном масштабе: рисунок на бумаге, решётку на прозрачной плёнке. | Для прямых полос — [animbar](https://github.com/jtojnar/animbar); у **FabObscura** [4](https://github.com/tichaesque/FabObscura) есть и криволинейные барьеры. Рисунок мотылька и разбиение на фазы здесь свои. |

<details open>
<summary>Пересобрать экспонаты и подставить свои работы</summary>

Из корня, Python 3. Для нарезки панорамы нужен Pillow ≥ 10; для подписей в GIF со сгибами — ещё и шрифты DejaVu Sans/Mono. Лента и проектор собираются одной стандартной библиотекой. Скрипты не обращаются к сети.

```sh
python3 atlas/samples/night_shift/bench.py
python3 atlas/samples/night_shift/crystal.py
python3 atlas/samples/night_shift/tape.py
python3 atlas/samples/night_shift/projector.py
```

Для такой склейки возьми три фото одинаковых пропорций. Выставь горизонт на одной высоте, а теги `</a><a>` поставь подряд **без пробела**. У каждого изображения в шаблоне ширина `33%`: три кадра умещаются в строку и на телефоне. Для варианта без ссылок достаточно одной строки:

```html
<p align="center"><img src="assets/night-shift/bench-glass.jpg" width="33%" alt="Лампа"><img src="assets/night-shift/bench-tape.jpg" width="33%" alt="Считыватель"><img src="assets/night-shift/bench-film.jpg" width="33%" alt="Проектор"></p>
```

</details>

### Забрать оформление

- **[Шаблон проекта](templates/PROJECT-README-TEMPLATE.md)** и **[шаблон профиля](templates/PROFILE-README-TEMPLATE.md)**. README публичного репозитория `логин/логин` появляется в профиле. Сами обложки: [«Чертёж»](assets/cover-project.svg) и [«Созвездие»](assets/cover-profile.svg).
- **Предыдущая шапка:** [узкая](assets/banner-compact.svg), [светлая](assets/banner-light.svg), [тёмная](assets/banner-dark.svg), [полоса-разделитель](assets/divider.svg). **Подпись с волной и печатью:** [самодостаточный SVG](assets/portfolio-signature.svg).
- **[Заготовка workflow для личной змейки](templates/profile-snake-workflow.yml)** рассчитана на Platane/snk и отдельную ветку с картинками. Это шаблон, а не включённая автоматизация; для просмотра выставки Actions не нужны.

<details open>
<summary>Скопировать мини-портфолио целиком</summary>

Положи изображения из архива в `assets/` рядом со своим README. Обложки здесь открывают файлы работ из `assets/`. Замени подписи и работы на свои.

```markdown
# Мастерская

[Кейс](assets/crystal-wipe.gif) · [Профиль](assets/repo-fingerprint.svg)

<p>
  <a href="assets/crystal-wipe.gif"><img src="assets/cover-project.svg" width="320" alt="К разбору проекта"></a>
  <a href="assets/repo-fingerprint.svg"><img src="assets/cover-profile.svg" width="320" alt="К профилю"></a>
</p>

## Кейс

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/crystal-wipe.png">
  <img src="assets/crystal-wipe.gif" width="576" alt="Каркас и свет на одной модели">
</picture>

Одинаковая камера, две обработки. Что изменилось и как это проверить?

## Профиль

![Отпечаток проекта](assets/repo-fingerprint.svg)
```

</details>

### Повторить мастерскую оформления

| Приём | Забрать и изменить | Откуда идея |
|---|---|---|
| Пейзаж за названием | «Север»: [широкая](assets/polar-cover.svg) и [узкая](assets/polar-cover-compact.svg) композиции; [широкий](assets/polar-cover-still.svg) и [узкий](assets/polar-cover-compact-still.svg) неподвижные оттиски. В [генераторе](atlas/samples/polar-press.py) поменяй короткое `NAME`, подпись `STRAP` и две палитры. | [Haikei](https://haikei.app/) раскладывает фон на волны и пики; здесь свой берег и завеса из кривых. Двигаются группы SVG, а не текст README. |
| Фон за текстом страницы | [Сайт одним HTML-файлом](atlas/north.html) + [фоновый слой без надписи](assets/polar-plate.svg) + оба кольца из строки ниже. Снимки для README: [960 × 600](assets/polar-page.png) и [360 × 640](assets/polar-page-compact.png). | У [Vanta](https://github.com/tengbao/vanta) фон прикрепляется к элементу сайта с помощью JS. Нашему примеру хватает CSS: слой закреплён за текстом, галочка ставит на паузу только его движение. |
| Линия и точка | [Перо](assets/ring-pen.svg) · [растр](assets/ring-screen.svg) · [генератор кольца](atlas/samples/print-ring.py). Из одной проекции берутся видимые линии поверхности и освещённость для пороговой матрицы Байера. | [Перьевой этюд Stéphane Tombeur в canvas-sketch](https://github.com/mattdesl/canvas-sketch/blob/master/examples/pen-plotter-circle-segments.js) и [виды дизеринга](https://github.com/makew0rld/dither). Оба наших оттиска — SVG без растровой подложки. |
| Серия марок | [Кристалл](assets/seal-crystal.svg) · [квартал](assets/seal-skyline.svg) · [кинолента](assets/seal-reel.svg). [Генератор](atlas/samples/maker-seals.py) берёт байты SHA-256 имени; одинаковое имя даёт ту же форму и палитру. Это не уникальный идентификатор. | [Jdenticon](https://jdenticon.com/) строит знаки из значения. У нас своя формула розетки, а [textPath](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/textPath) укладывает буквы по кольцу. |
| Модульный форзац | [Узор](assets/tile-frieze.svg) · [проявленная дорожка](assets/tile-route.svg) · [четыре строки набора и трассировка](atlas/samples/tile-frieze.py). Цифра выбирает ориентацию плитки, не цвет. | [Truchet Tiles](https://github.com/evoluteur/truchet-tiles) показывает, как из поворотов одного квадрата получаются петли. В README вместо редактора — наш набор и второй оттиск внутри `<details>`. |

<details open>
<summary>Вставить обложку, напечатать свою марку или открыть фон на весь экран</summary>

Скопируй четыре файла `polar-cover*.svg` в `assets/` рядом с README. У каждого размера есть завершённый неподвижный вариант; если условия `<source>` не поддерживаются, останется обычный `<img>`. Краски дня и ночи заданы **внутри** SVG.

```html
<picture>
  <source media="(max-width: 600px) and (prefers-reduced-motion: no-preference)" srcset="assets/polar-cover-compact.svg">
  <source media="(max-width: 600px)" srcset="assets/polar-cover-compact-still.svg">
  <source media="(prefers-reduced-motion: no-preference)" srcset="assets/polar-cover.svg">
  <img src="assets/polar-cover-still.svg" width="100%" alt="gitEdit — Мастерская README. Северное сияние над грядой гор; название остаётся на месте.">
</picture>
```

Все векторные листы этой мастерской собираются из корня репозитория на Python 3, без дополнительных пакетов, шрифтов для загрузки, токенов и Actions:

```sh
python3 atlas/samples/polar-press.py
python3 atlas/samples/print-ring.py
python3 atlas/samples/maker-seals.py
python3 atlas/samples/tile-frieze.py
# Своя марка: ключ рисунка, файл и надпись. Без --orbit буквы стоят на месте.
python3 atlas/samples/maker-seals.py my-project my-mark.svg --label 'Мой проект' --orbit
```

**Чтобы получить фон под обычным текстом**, распакуй ZIP репозитория и открой `atlas/north.html` в браузере. Сборка или сервер не нужны. Это отдельная страница: ссылка на `.html` в списке файлов GitHub показывает **исходник**, а не действующий сайт. Для публикации подойдёт [GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages); бюро «Север» осталось офлайн-примером, а отдельная страница отведена студии «Грань».

**Почему не `<style>` в README?** В [описании обработки GitHub Markup](https://github.com/github/markup#github-markup) есть отдельный этап очистки HTML. При проверке через GitHub `/markdown` блок `<style>` стал текстом, а у обычного `<div>` исчезли `class` и `style`. `<picture>` и условия `media` у `<source>` сохранились. Поэтому пейзаж с надписью экспортирован как картинка, а не как попытка оформить `body` страницы GitHub.

</details>

### Откуда взялись экспонаты

| Экспонат | Готовый файл и воспроизводимый исходник |
|---|---|
| Зеркальный конёк | [Опыт FeichenFD с цилиндрическим зеркалом](https://github.com/FeichenFD/cylindricalmirror/blob/e64bd8cf896f9e0e85fdb997b331ab9c9aae168e/README.md) · [как рассчитан наш лист и где поставить зеркало](atlas/samples/catoptric/README.md). |
| Одна форма, три тени | [Кинопетля](assets/shadow-type/git.gif) · [неподвижный лист](assets/shadow-type/proof.png) · [та же сетка в STL](assets/shadow-type/git.stl). Идея трёх проекций — [модель букв в OpenSCAD у ondras/3](https://github.com/ondras/3/blob/3749f6a674fc7fdc233ff7aea082af28939f5c2b/geb.scad). Наш [генератор](atlas/samples/shadow_type.py) оставляет в сетке 7 × 7 × 7 только ячейки, разрешённые всеми тремя силуэтами. Кадры и STL построены по одним граням. Пересборка: `python3 atlas/samples/shadow_type.py` (Python 3.10+, Pillow и шрифты DejaVu). |
| Аурелия | [Стереозапись](assets/aurelia/aurelia.wav) · [контур и его два канала](assets/aurelia/trace.png). Приём — [осциллографический синтез у James Ball](https://github.com/jameshball/osci-render/blob/25f5938e5983af8803b5b090176bde1b7e35180e/README.md); [ещё один пример и разбор](atlas/inspiration.md). Наш [синтезатор](atlas/samples/aurelia/xy_signal.py) записывает только PCM. [Сборка GIF, PNG и осциллографа](atlas/samples/aurelia/render.py): `python3 atlas/samples/aurelia/render.py` (Python 3.10+, Pillow ≥ 10 и шрифты DejaVu). |
| Сумеречный лист | [Прозрачный PNG](assets/twilight/glass.png) · [проба на двух фонах](assets/twilight/proof.png). Приём в действии — [демо HideImageMaker](https://github.com/wuyr/HideImageMaker/blob/9fc2d095f4c7bd1119f1be35c4080cfe03472553/preview.gif); наши [печатные формы и разбор](atlas/inspiration.md). [Пересборка](atlas/samples/twilight/print.py): `python3 atlas/samples/twilight/print.py` (Python 3.10+, Pillow и шрифты DejaVu). |
| Наборный склад | [Как набрана игра Fontemon](https://github.com/mmulet/code-relay/blob/3a6b651445aac3b8dc6fad64b4234b6950828dbe/markdown/HowIDidIt.md) · [сборка нашего шрифта из плана комнаты](atlas/samples/typecase/README.md). |
| Город вкладов | [GIF](assets/contribution-city.gif) · [полный неподвижный кадр](assets/contribution-city.png) · [скрипт экспорта](atlas/samples/render-city.py). Кадры сняты с [оригинального SVG yoshi389111](https://github.com/yoshi389111/github-profile-3d-contrib/blob/e235d118909be71eb7edb05482a3de4e76156df3/docs/demo/profile-night-view.svg) (© SATO, Yoshiyuki, [MIT](assets/licenses/contribution-city-MIT.txt)). В оригинале `dur="3s"`, `repeatCount="1"`: при открытии файла с начала виден ещё один проход. Здесь первый кадр уже заполнен, затем идёт обратный ход и повтор роста. |
| Змейка | [GIF](assets/snake-weeks.gif) · [PNG](assets/snake-weeks.png) · [данные за 112 дней](atlas/samples/snake-weeks.csv) · [наш отрисовщик](atlas/samples/render-calendar.py). Идея календаря — [Platane/snk](https://github.com/Platane/snk). Это собственный маршрут по **коммитам репозитория**, не копия рисунка Platane и не календарь вкладов пользователя. Даты коммитера в UTC посчитаны по [Commits API LazyGit, страницы по 100 записей](https://api.github.com/repos/jesseduffield/lazygit/commits?sha=bb64e3ccb6524368945ba0dfd3134b4189644eed&since=2025-01-06T00:00:00Z&until=2025-04-27T23:59:59Z&per_page=100). |
| Квартал в 3D | [STL 16 недель](assets/weekly-skyline.stl) · [генератор на чистом Python](atlas/samples/weekly-skyline.py). Читает тот же CSV, печатает два треугольника на каждую сторону дома. `python3 atlas/samples/weekly-skyline.py` обновляет STL и [статичный вид](assets/weekly-skyline.svg), не переписывая README. |
| Грань · кинетический кабинет | [Кинопетля](assets/crystal-theatre.gif) · [стоп-кадр](docs/poster.jpg) · [текстурированная капсула GLB](docs/malachite.glb). [Как изготовить модель, собрать просмотрщик, записать клип и вставить его в другой README](studio/README.md). Сетка граней взята из [crystal.stl](assets/crystal.stl); UV, карты материала и анимация добавлены при сборке GLB. Обычный STL хранит геометрию, а не текстуры и клипы. [Исходный парусник](https://github.com/overbaffe1/MyWorkAiBrain/blob/4131aaf20ce8aa92066aaab203ee7a465cad6d91/presentations/cantillon/models/glb/ship.glb) загружается из MyWorkAiBrain только по выбору; это GLB со скелетом, не его одноцветный STL-слепок. |
| Сетка ↔ свет | [GIF](assets/crystal-wipe.gif) · [кадр сравнения](assets/crystal-wipe.png) · [сетка](assets/crystal-wire.png) · [свет](assets/crystal-light.png) · [отрисовщик по настоящему STL](atlas/samples/render-passes.py). Ползунок для сайта и GIF-переход для документа — два подхода у [Knight Lab](https://juxtapose.knightlab.com/) ([JuxtaposeJS](https://github.com/NUKnightLab/juxtapose)). Здесь свой GIF, без встроенного JS. |
| Оттиск символами | Тот же `render-passes.py --stamp` печатает проекцию гранями разной плотности. Ещё один подход к графике в терминале — [Chafa](https://github.com/hpjansson/chafa); наш оттиск рассчитан из вершин, а не взят из чужого скриншота. |
| Отпечаток репозитория | [Широкий SVG](assets/repo-fingerprint.svg) · [мобильный SVG](assets/repo-fingerprint-compact.svg) · [скрипт по `git ls-tree`](atlas/samples/repo-fingerprint.mjs). Идея упаковки файлов в круги — [эксперимент GitHub Next](https://githubnext.com/projects/repo-visualization/) и [реальный README с repo-visualizer](https://github.com/githubocto/repo-visualizer-demo). У нас статичный экспорт D3, не iframe и не запущенный Action. |
| Видео, терминал, рисунок | Вложение взято из [README LazyGit](https://github.com/jesseduffield/lazygit#readme). Наши [терминальная запись `.cast`](atlas/samples/facet-count.cast), [GIF](assets/facet-count.gif) и [PNG](assets/facet-count.png); похожие инструменты — [asciinema/agg](https://github.com/asciinema/agg) и [VHS](https://github.com/charmbracelet/vhs). Для схемы рядом — [файл D2](atlas/samples/staging.d2) и [экспорт SVG](assets/staging.svg). |
| Кинолента, печать, шахматы | [Граф веток](assets/commit-reel.svg), [ризограф](assets/relief-riso.svg), [фосфор](assets/relief-phosphor.svg), [палитры CSV](atlas/samples/palettes.csv), [мастер печатного листа](atlas/samples/atlas-plate.svg), [PNG](atlas/samples/social-preview.png), [PDF](atlas/samples/field-sheet.pdf), [наш этюд](assets/mate-in-one.svg). У [Tim Burgan](https://github.com/timburgan/timburgan#tims-community-chess-tournament) ход делают через Issues; здесь это задача с открываемым ответом. |

<details open>
<summary>Повторить экспорт: геометрия, календарь и карта файлов</summary>

Из корня репозитория, с Python 3, Pillow и шрифтами DejaVu Sans:

```sh
python atlas/samples/render-passes.py
python atlas/samples/render-passes.py --stamp
python atlas/samples/render-calendar.py
```

Для отпечатка нужен Node.js и `d3-hierarchy@3`. Передай нужный коммит вместо `11ea344`: скрипт обновит обе раскладки и напечатает общий размер. Для чужого SVG города отдельно нужны Playwright и Chromium; скрипт экспорта принимает файл ровно той версии, на которую ведёт ссылка в таблице.

```sh
npm install --no-save --package-lock=false d3-hierarchy@3
node atlas/samples/repo-fingerprint.mjs 11ea344
```

</details>

### Рецепты GitHub Markdown

<details>
<summary>3D, карты, формулы и Mermaid</summary>

- **STL:** вставь полный **текст** [crystal.stl](assets/crystal.stl) между строками ` ```stl ` и ` ``` `. Имя файла или двоичный STL в блоке не сработают. [Блокнот](atlas/samples/crystal.ipynb) проверяет вершины, рёбра и грани. Для объёмного календаря вместо картинки есть генератор STL [gh-skyline](https://github.com/github/gh-skyline).
- **Карты:** точно так же вложи [данные маршрута](assets/survey.geojson) в `geojson`, [данные двух листов](assets/sheets.topojson) — в `topojson`. В координатах сначала долгота. [Документация встроенных просмотрщиков](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams).
- **Как сделаны картинки на витрине:** [скрипт экспорта схем](atlas/samples/render-diagrams.sh) использует Mermaid CLI 11.12.0 (`mmdc` в `PATH`), Chromium и [палитру](atlas/samples/diagram-style.json). Результат — PNG в `assets/mermaid/`. Источники: [коммиты](atlas/samples/commits.mmd), [размеры](atlas/samples/file-sizes.mmd), [потоки](atlas/samples/sketch-flow.mmd), [цветопроба](atlas/samples/edition.mmd), [доли](atlas/samples/ink-share.mmd), [сроки](atlas/samples/schedule.mmd), [презентация](atlas/samples/presentation.mmd), [диалог](atlas/samples/task-sequence.mmd). Данные карт и копии файлов для отдельных просмотрщиков обновляет [экспорт листов](atlas/samples/file_plates.py); модели и данные в `atlas/samples/` по-прежнему доступны по старым адресам.
- **Mermaid в своём Markdown:** возьми [схему состояний](atlas/samples/edition.mmd) или короткий пример ниже. Для графиков есть [XY](https://mermaid.js.org/syntax/xyChart.html) и [Sankey](https://mermaid.js.org/syntax/sankey.html); версия движка на GitHub может отличаться от [редактора](https://mermaid.live/).

````markdown
```mermaid
flowchart LR
    A[Эскиз] --> B{Цветопроба}
    B -->|Утвердить| C[Печать]
    B -->|Изменить| A
```

В строке: $F=8$. Отдельная формула:

```math
V-E+F = 6-12+8 = 2
```
````

</details>

<details>
<summary>Тема, размер экрана, уменьшение движения и видео</summary>

Браузер использует первый подходящий `<source>`. Для GIF сверху нужен статичный кадр, для карты файлов — вертикальная компоновка на телефоне, для двух оттисков — выбор по теме. Вот готовый блок города:

```html
<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/contribution-city.png">
  <img src="assets/contribution-city.gif" width="680" alt="Ночной город вкладов">
</picture>
```

```html
<picture>
  <source media="(max-width: 600px)" srcset="assets/repo-fingerprint-compact.svg">
  <img src="assets/repo-fingerprint.svg" width="650" alt="Отпечаток репозитория">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/relief-phosphor.svg">
  <img src="assets/relief-riso.svg" width="340" alt="Оттиск горного рельефа">
</picture>
```

На GitHub автозапуск GIF зависит и от **Settings → Accessibility → Motion → Autoplay animated images** ([справка GitHub](https://docs.github.com/en/account-and-profile/how-tos/account-settings/managing-accessibility-settings#managing-motion)). README не должен переопределять выбор читателя. Для **видеоплеера** перетащи MP4 в поле редактора GitHub и оставь выданный URL вложения отдельным абзацем. `![демо](demo.mp4)` — синтаксис изображения, не плеера.

Подпись и волну можно нарисовать локально, как в карточке профиля, или получить из [Typing SVG](https://readme-typing-svg.demolab.com/demo/) и [Capsule Render](https://github.com/kyechan99/capsule-render):

```markdown
![Печатающийся текст](https://readme-typing-svg.demolab.com?size=22&width=640&lines=Creative+coding;Procedural+3D)
![Волна](https://capsule-render.vercel.app/api?type=waving&color=gradient&height=150&text=Portfolio&animation=fadeIn)
```

</details>

<details>
<summary>Бейджи, динамические счётчики и плитка стека</summary>

[Shields.io](https://shields.io/) рисует плашки, [Simple Icons](https://simpleicons.org/) даёт названия логотипов, [Skill Icons](https://github.com/tandpfun/skill-icons) собирает плитку. Стили: `flat`, `flat-square`, `for-the-badge`, `plastic`, `social`. В тексте бейджа пробел кодируется как `%20`, дефис — `--`, подчёркивание — `__`, плюс — `%2B`, процент — `%25`. `color` меняет правую часть плашки, `labelColor` — левую.

```markdown
![Blender](https://img.shields.io/badge/Blender-bpy-EA7600?style=flat-square&logo=blender&logoColor=white)
![Telegram](https://img.shields.io/badge/Telegram-26A5E4?style=flat-square&logo=telegram&logoColor=white)
[![К кейсу](https://img.shields.io/badge/Смотреть-Кейс-8463A2?style=for-the-badge)](assets/crystal-wipe.gif)
![Обновление](https://img.shields.io/github/last-commit/overbaffe1/gitEdit?style=flat-square)
![Размер](https://img.shields.io/github/repo-size/overbaffe1/gitEdit?style=flat-square)
![Звёзды](https://img.shields.io/github/stars/overbaffe1/gitEdit?style=flat-square)
![Стек](https://skillicons.dev/icons?i=py,blender,ts,react,docker,linux&theme=dark&perline=6)
```

Для статуса реально существующего workflow: `https://img.shields.io/github/actions/workflow/status/<USER>/<REPO>/ci.yml`. Плашка со словом *passing* сама ничего не проверяет. Ещё заготовки: [Markdown Badges](https://github.com/Ileriayo/markdown-badges).

**Технологические метки — строки для копирования:**

```markdown
![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=flat-square&logo=python&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-5.x-3178C6?style=flat-square&logo=typescript&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-ES2023-F7DF1E?style=flat-square&logo=javascript&logoColor=black)
![Node.js](https://img.shields.io/badge/Node.js-20%20LTS-339933?style=flat-square&logo=nodedotjs&logoColor=white)
![React](https://img.shields.io/badge/React-19-20232A?style=flat-square&logo=react&logoColor=61DAFB)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white)
![C++](https://img.shields.io/badge/C%2B%2B-20-00599C?style=flat-square&logo=cplusplus&logoColor=white)
![Rust](https://img.shields.io/badge/Rust-000000?style=flat-square&logo=rust&logoColor=white)
![Go](https://img.shields.io/badge/Go-00ADD8?style=flat-square&logo=go&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Ready-2496ED?style=flat-square&logo=docker&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white)
![Blender](https://img.shields.io/badge/Blender-bpy-EA7600?style=flat-square&logo=blender&logoColor=white)
![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?style=flat-square&logo=pytorch&logoColor=white)
![Linux](https://img.shields.io/badge/Linux-FCC624?style=flat-square&logo=linux&logoColor=black)
![License MIT](https://img.shields.io/badge/License-MIT-22C55E?style=flat-square)
```

</details>

<details>
<summary>Колонки, загадка, клавиши, цветное оповещение и сноска</summary>

```html
<img align="right" width="36%" src="assets/relief-riso.svg" alt="Оттиск справа">
<p>Подпись обтекает рисунок слева.</p>
<br clear="right">

<details>
<summary>Проверить ответ</summary>
<p>Лa8#. Для раскрытия с клавиатуры — <kbd>Enter</kbd>.</p>
</details>
```

```markdown
> [!TIP]
> Оставь неподвижный кадр тем, кто предпочитает читать без анимации.

- [x] Результат виден на странице.[^demo]

[^demo]: Уточнение или источник данных.
```

Для остальных цветов используй `NOTE`, `IMPORTANT`, `WARNING` или `CAUTION`. Для подписи над иероглифами — `<ruby>色見本<rt>いろみほん</rt></ruby>`, для индексов — `<sub>` и `<sup>`.

</details>

**Ещё примеры и первоисточники:** [атлас форматов](atlas/README.md) · [карты и STL](atlas/relief.md) · [набор текста и диаграммы](atlas/native.md) · [приёмы из других проектов](atlas/inspiration.md) · [что оформляется вне README](atlas/surfaces.md). Идея навигации обложками встречается, например, у [Ray Tracing in One Weekend](https://github.com/RayTracing/raytracing.github.io#readme).
