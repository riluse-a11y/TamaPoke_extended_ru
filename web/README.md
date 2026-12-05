# TamaPoke web installer (форк RU)

Пользователям нужна только одна страница:

## https://riluse-a11y.github.io/TamaPoke_extended_ru/web/

Ни ZIP, ни Arduino, ни ручной прошивки через `esptool` не нужно: страница шьёт
прошивку и заливает спрайты прямо из браузера.

Страница использует [ESP Web Tools](https://esphome.github.io/esp-web-tools/)
для прошивки и **Web Serial** для заливки спрайтов на microSD по протоколу `PUT`
(тому же, что в `tools/send_sd.py`).

## Содержимое

- `index.html` — страница (прошивка + загрузчик спрайтов), интерфейс на русском.
- `manifest.json` — конфиг ESP Web Tools (раздельные части прошивки).
- `firmware/tamapoke-1.36.2-ru-*.bin` — части прошивки, сохраняющие сейв.
- `sprites.pak` — спрайты и миниатюры для №1–251 (TPAK).
- `sprites-gen3-update.pak` — спрайты для №252–386 **и полный файл миниатюр на
  386 записей**. Обязателен: без него у покемонов Хоэнна не будет картинок, а
  Покедекс останется с 251 миниатюрой.

Оба пака отправляются по очереди, вторым идёт Gen-3: он перезаписывает файл
миниатюр полным.

## Пересборка

После изменения прошивки или спрайтов:

```powershell
# прошивка (PlatformIO, из корня репозитория)
pio run
# затем скопировать .pio/build/tamapoke-ru/{firmware,bootloader,partitions}.bin
# в web/firmware/tamapoke-1.36.2-ru-*.bin и обновить manifest.json
```

Спрайты собираются из PMD SpriteCollab скриптами `tools/make_thumbs.py`,
`tools/pack_bundle.py` (см. `tools/assets/README.md`).

## Локальная проверка

Web Serial и ESP Web Tools требуют **secure context**: `https://` или
`http://localhost`.

```powershell
cd web
python -m http.server 8000
# открыть http://localhost:8000 в Chrome/Edge
```

## Что делает пользователь

1. **Установить TamaPoke** → шьёт прошивку (выбрать USB-порт; галочку «Erase
   device» ставить только для чистой платы, при обновлении — снять, чтобы
   сохранить питомца).
2. **Подключить плату** + **Загрузить спрайты** → скачивает `sprites.pak` и
   `sprites-gen3-update.pak` и копирует их на microSD по USB (прогресс-бар,
   ~110 МБ). Окно установки из шага 1 надо закрыть: порт может занимать только
   одна программа.
3. Перезагрузить плату кнопкой PWR → выбрать регион и стартового покемона.

Скрытая опция «выбрать вручную» позволяет продвинутым пользователям отправить
свои `.bin`.

## Хостинг

`sprites.pak` и `sprites-gen3-update.pak` раздаются напрямую с GitHub Pages,
чтобы загрузчик работал в один клик. Релизные ассеты — только как резерв.

Спрайты — PMD SpriteCollab, CC BY-NC (некоммерческое распространение с
указанием авторства разрешено); см. [`../CREDITS.md`](../CREDITS.md).

## Деплой (GitHub Pages)

1. Settings → Pages → источник: ветка `main`, папка `/`.
2. URL инсталлера: `https://riluse-a11y.github.io/TamaPoke_extended_ru/web/`.

## Ограничения

- Только десктопные **Chrome/Edge** (в Firefox/Safari нет Web Serial).
