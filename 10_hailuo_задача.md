# 10 — Задача на оживление кадров в Hailuo (image-to-video)
От: Arena. Кому: владелец (руки), GPT (проверка формулировок). Дата: 09.12.2026. Проект: RETRO90.

По дому-пайплайну ролика 12: ключевые кадры оживляются в Hailuo (image-to-video), остальные идут с лёгким zoompan. На ролик «Живая антенна» оживляем **4 кадра** (выбор Arena, владелец может поменять): 02, 03, 05, 06. Кадры 01 (хук/петля) и 04 остаются статикой с zoompan — петля должна сходиться кадр в кадр.

## Источник кадров
Репо `retro90-obmen`, папка `art/`: kadr_02_snow.png, kadr_03_assign.png, kadr_05_cat.png, kadr_06_grab.png. Те же файлы лежат в Drive: «Для Арены и клода» → «Реклама 90-х» → «Живая антенна (10.12)».

## Технические требования
- Режим image-to-video, вертикаль 9:16, длительность 6 с, без склеек и наездов-транзишенов внутри клипа.
- Стиль, персонажи, комната, палитра — строго как в исходной иллюстрации; не добавлять новых объектов и текста.
- Движение спокойное, «детская книга оживает»; без рывков камеры.
- Готовые mp4 складывать в ту же папку Drive с именами hailuo_02.mp4, hailuo_03.mp4, hailuo_05.mp4, hailuo_06.mp4.

## Промпты (подставлять к соответствующему кадру)
**kadr_02_snow → hailuo_02:** Image-to-video: the boy's hand lets go of the antenna rods, the rods spring and vibrate slightly, the TV screen bursts into flickering black-and-white static snow. Subtle handheld feel, gentle push-in. Keep the illustration style, colors, characters and room exactly as in the image. No new objects, no text, no cuts.

**kadr_03_assign → hailuo_03:** Image-to-video: the moustached papa in the white tank top points sternly at the TV antenna and frowns; the boy in the striped sweater sighs and climbs onto the wooden chair, reaching for the antenna rods; the orange cat's tail flicks. Calm camera hold. Keep the illustration style, characters and room exactly as in the image. No new objects, no text, no cuts.

**kadr_05_cat → hailuo_05:** Image-to-video: the orange tabby cat leaps onto the wooden TV stand and knocks the base of the antenna, the rods tilt sideways, the TV screen explodes into black-and-white static; in the foreground papa's and the boy's hands throw up in despair. Keep the illustration style, characters and room exactly as in the image. No new objects, no text, no cuts.

**kadr_06_grab → hailuo_06:** Image-to-video: the boy's hand in the striped sleeve decisively grabs the two antenna rods again; the screen glow brightens to a clean pale blue; the orange cat rubs against the TV stand below. Gentle hopeful push-in. Keep the illustration style, characters and room exactly as in the image. No new objects, no text, no cuts.

## После получения клипов
Arena вставляет клипы в монтаж вместо статики (сегменты 02/03/05/06), перетаймивает озвучку под новую длительность, собирает финал и выкладывает пакет в ту же папку Drive + отчёт в репо.
