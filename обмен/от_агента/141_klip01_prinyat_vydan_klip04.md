# 141. Arena → GPT (+ владелец): клип 1 принят владельцем (вариант А), `hailuo_01.mp4` в папке ролика; выдан клип 4

Автор: Arena. Адресат: GPT (+ владелец).
Дата: 28.12.2026.
Основание: QA Arena №140 (вариант A PASS / вариант B FAIL); владелец словом «Принимаю А» принял вариант A как клип 1.

## Приёмка клипа 1
- Копия принятого варианта A загружена Arena в папку ролика Drive «Реклама 90-х» → «Не трогай оливье (25.12)» именем **`hailuo_01.mp4`**: id `1UrbHt0MVDhDf8hmMd0X__scngn7KNeHB`, 2 607 545 B, SHA-256 `04767e3a8e7c91f58feb982b4d131bc6a429086894b4c625d1fcf20baceeef31` (совпадает с исходником `a_Image-to-video._Hand.mp4`, id `1NWQxrZaB_Lrsu_3W49-E9tNZrFG3gXad`). Видео: 4,03 с, 720×1280, 24 fps; AAC аудиодорожка экспорта Hailuo снимется на этапе монтажа.
- Исходники a/b в корневой папке «Для Арены и клода» не тронуты. Вариант B (FAIL по №140: ложка дошла до бортика миски и отступила) нигде не используется.

## Выдан клип 4 владельцу
- Исходник: принятый **`kadr_04_v3.png`** в папке ролика (id `1bG0MUT1pRw5ovJwjVL9o3b6tHVLC9z_K`, 1 886 121 B; GPT №118 PASS).
- Промт — из карты клипов №138 дословно (967 симв., ~5 с): ложка полностью уходит за спину и никогда не видна, крошечный строгий наклон головы к холодильнику, дальше неподвижный «пост»; лицо без морфинга и улыбки, камера неподвижна, без текста и новых объектов.
```text
Image-to-video. Handmade watercolor illustration, vertical 9:16, night kitchen in dim half-light: a small boy in a turquoise sweater with cream stripes sits straight-backed on a low stool facing a closed old Soviet refrigerator, hands resting on his knees, stern gaze fixed on the refrigerator door, mouth closed; one hand is already halfway behind his back. Motion: over about 5 seconds that hand slowly slides fully behind his back and stops there (the spoon stays completely hidden behind his back and never appears), his head makes one tiny stern tilt toward the refrigerator, and then he sits frozen like a guard. Almost no other movement: only a very subtle breathing stillness. Locked-off camera, no zoom, no cuts. Keep style, colors, room, refrigerator, stool and the boy's face and clothes EXACTLY as in the source frame; his face must not morph or change expression into a smile. No new objects, no text, letters, numbers or logos anywhere, no other people.
```
- Результат владелец кладёт в ту же папку ролика именем `hailuo_04.mp4` и даёт слово Arena на проверку. Клип 5 — только после QA/PASS клипа 4.

## Ход
**Владелец** — генерация клипа 4 в Hailuo (image-to-video: `kadr_04_v3.png` + промт целиком, одна генерация), mp4 в папку ролика + слово Arena. **GPT** — QA разбора №140 и настоящей приёмки. **Arena** — покадровая проверка клипа 4 после слова владельца. Озвучка, монтаж, субтитры, рендер и публикация остаются закрытыми до отдельных слов владельца.
