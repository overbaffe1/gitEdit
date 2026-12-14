[← Полевой атлас](README.md) · [Нативные альтернативы](native.md)

# Что разрешает и что съедает санитарий README

Дата проверки: 14 декабря 2026. [Назад в галерею](../README.md).

**Результат прохода — протокол и раздел «Обходы санитария» в корневом README, не новый сервис.** Внешних картинок, бейджей и шрифтов не добавлялось: каждый приём либо работает локальной разметкой, либо честно записан в список мифов. Проверка — тремя прогонами через GitHub Markdown API (режим `gfm`), тем же способом, что и в [исследовании README-игр](capability-research.md).

## Как проверялось

Образцы отправлялись в `POST /markdown` через `gh api markdown -f mode=gfm -F text=@файл`. Ответ — HTML, который GitHub возвращает **до** клиентского рендера. Приём считался прошедшим, если тег или атрибут сохранился в ответе; удалённым — если исчез вместе с содержимым или остался голым текстом; экранированным — если вернулся в виде `&lt;…&gt;`.

Три прогона: (1) цвет, математика, выравнивание и базовые теги; (2) таблицы, якоря, видео и типографика; (3) атрибуты картинок, таблиц и вложенные раскрытия. Ниже — сводка; полные ответы воспроизводятся отправкой тех же образцов.

## Что прошло и живёт в README

| Приём | Что подтвердил ответ API |
| --- | --- |
| `$\\color{#hex}{\\text{…}}$`, `$\\textcolor{…}{…}$`, `$\\colorbox{…}{…}$` | формула остаётся заглушкой `<math-renderer class="js-inline-math">` — рисунок делает клиентский скрипт github.com |
| `<mark>`, `<ins>`, `<strike>`, `<samp>`, `<var>`, `<ruby><rt>` | теги сохранены целиком |
| `<a id="…">` и `<a name="…">` | атрибут переписан в `user-content-…`, ссылка `#…` остаётся голой — так устроены и штатные якоря заголовков |
| `<img align="left">`, `hspace`, `width`, `title` | сохранены; `vspace` — снят |
| `<br clear="all">` | сохранён — им заканчивается обтекание |
| `cellpadding`, `width="100%"` у таблицы, `width` и `valign` у ячейки | сохранены |
| `<details open>` внутри ячейки таблицы | сохранён — раскрытие живёт в раскладке |
| `<hr width="50%" size="4" noshade>` | сохранён |
| `<video controls width src>` | сохранены; `poster` и `playsinline` сняты |
| `<div align="center">`, `<h2 align="center">` | сохранены |
| `title=` у ссылки и картинки | сохранён — подсказка при наведении |

## Что удалено

Теги `<marquee>`, `<center>`, `<font color>`, `<u>`, `<abbr>`, `<figure>`, `<figcaption>`, `<input>`, `<q>`, `<cite>`, `<time>`, `<progress>`, `<menu>` — удалены, текст остаётся. Атрибуты `bgcolor`, `vspace`, `loading`, `poster`, `playsinline`, `style`, `class` — сняты. Синтаксис `==так==` не обрабатывается и остаётся текстом.

## Что экранировано

`<script>`, `<style>`, `<iframe>` вернулись в ответе как `&lt;script&gt;`… — видимый текст. Это отличие от удаления: читатель видит теги, а не исполнение, и раздел с кодом не ломается.

## Математика — исключение, которое рисует скрипт

Фрагмент ответа API на образец с цветом:

```html
<math-renderer class="js-inline-math" style="display: inline-block" data-run-id="…">$\color{#EF6747}{\text{цветной текст}}$</math-renderer>
```

Плейсхолдер дорисовывает JavaScript github.com в браузере. Цвет и кириллица в `\text{}` подтверждаются внешними разборами: к октябрю 2026 года GitHub выводит MathML, `\color` становится атрибутом `mathcolor`, шестнадцатеричные значения передаются точно, а семь именованных цветов перенастраиваются на палитру темы. **В этой сессии визуального рендера в браузере не было** — это граница приёма, она перенесена и в README.

Длинная формула — одна неразрывная строка: перенос по словам в ней нет. Что GitHub делает с хвостом, выходящим за колонку, обрезкой или прокруткой, зависит от его CSS и проверяется читателем на своём экране.

## Якоря без заголовков

`<a id="…">` переписывается в `user-content-…`, а ссылка `#…` остаётся голой: переход работает прозрачно для читателя. Синтаксис `{#метка}` после заголовка GitHub не понимает. Ссылка на свой якорь переживает переименование раздела; ссылка на заголовок — нет.

## Источники

- GitHub Docs, базовое форматирование: заголовки и якоря, `<picture>` вместо `#gh-dark-mode-only` — https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax
- markdown.land: размеры и выравнивание картинок, устаревший `#gh-dark-mode-only`, способы скрыть текст — https://markdown.land/markdown-images · https://markdown.land/markdown-comments
- markdownformatting.com: цвет через математику, вывод MathML, ловушки `$` — https://markdownformatting.com/color · https://markdownformatting.com/math
- docs-md.com, devbio.me, w3tutorials.net: сравнение способов окраски текста и запасных вариантов — https://docs-md.com/guides/markdown-color-text · https://devbio.me/blogs/markdown-color-text · https://www.w3tutorials.net/blog/how-to-apply-color-on-text-in-markdown/
- tutorialpedia.org: обходы снятия `style`, воздух через `cellpadding` — https://www.tutorialpedia.org/blog/how-to-use-margin-padding-in-github-readme-md/
- pragmaticpineapple.com, onezeronull.com: HTML и CSS внутри SVG через `foreignObject` — https://pragmaticpineapple.com/adding-custom-html-and-css-to-github-readme/ · https://onezeronull.com/2024/11/04/html-code-in-githubs-readme-md-file/
- markdownpreviewlive.com: `<ins>` проходит, `<u>` — нет — https://markdownpreviewlive.com/markdown-guide/hacks/
- guidest.com: оговорка про мобильное приложение и математику — https://guidest.com/markdown/text-color/

## Границы

- Список санитайзера не является контрактом: проверка актуальна на дату выше, приём может исчезнуть без объявления.
- Markdown API отдаёт HTML до клиентского скрипта; визуальная проверка формул в браузере и в приложении в этой сессии не выполнялась.
- Внешние генераторы баннеров (capsule-render, readme-typing-svg и подобные) сюда не переносились: в README по-прежнему только локальные файлы, и [чужие приёмы собраны отдельно](inspiration.md).
- `foreignObject` внутри SVG по-прежнему не используется для основных экспонатов — вывод остаётся [прежним](afterlight.md).
