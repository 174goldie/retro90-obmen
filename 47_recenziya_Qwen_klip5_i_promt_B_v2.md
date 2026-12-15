# 47. Рецензия клипа 5 от Qwen (zds_1f4dc6…mp4): геометрия PASS, движения НЕТ, водяной знак → FAIL. Промт B v2

Дата: 15.12. Файл: zds_1f4dc60c492b56a9b4967512589918de.mp4, id 1LKYhFNGWVpM8gh5nOyM8-nBrxA-Qvnz1, 5.16 s, 720×1278 (0.5634, допуск ±0.002), 24 fps, дорожка aac ЕСТЬ (на монтаже выбрасываем, озвучка своя).
Листы: rp_docs/hailuo_clips/clipQ1/ (sheet_full.png, sheet_zoom.png). Старт = 05.png, MSE 36 — лучшая точность старта из всех попыток.

## PASS по геометрии и заморозкам (впервые!)
- Карандаш во всех 8 контрольных кадрах сидит в зубьях правой катушки, угол не меняет, за кадр не уходит.
- Лента: одна натянутая нить по нижней кромке сквозь центральное нижнее окно; оба соединения «катушка → угловой ролик» непрерывны на 0 / середине / конце; провисаний и дуг нет.
- Кассета, кисти, скатерть, цветы, фон недвижны; лица в кадре нет; стиль матовая акварель удержан; камера стоит.

## FAIL по двум пунктам
1. **Движения намотки нет.** Карандаш не описывает орбиту вокруг ступицы, правая катушка не толстеет, левая не худеет, нить не едет. Клип = живая статика с микродрожью (окна движения 177–899 MSE при почти стопе 3.5→4.2 = 177). Под реплику R5 «кручу сам» это не работает.
2. **Водяной знак Qwen** внизу кадра (виден на sheet_full.png). Промтом он не убирается; если Qwen не умеет без знака — на монтаже лечу punch-in 6% для слота 5, но лучше дубль без знака.

## Хронометраж
5.16 s против слота 6.4 s: замедление 15% (допуск) + стоп-кадр 0.5 s в хвост — технически готово, но только после PASS по движению.

## Вердикт: FAIL. Дубль по PROMPT B v2 (ниже): явная орбита карандаша вокруг ступицы, рост/убыль катушек, движение нити, запрет знака.

---

## PROMPT B v2 — CLIP 5 (source image: 05.png) — 6.4 s — 1548 chars

Image-to-video from this vertical frame. Hand-made 2D illustration, dense matte watercolor on grainy paper, thin uneven ink line, palette ochre, brick red, cream, dusty turquoise; post-Soviet apartment, 1994. Keep style, paper grain, palette and all outlines identical every frame; zero style drift.
The ONE motion of the clip, 0-6.4 s: the child's wrist circles the yellow pencil with pink eraser around the RIGHT reel hub in a slow even orbit, three full circles total; the pencil stays gripped in the reel teeth the whole time and never leaves them; with every circle the right reel's brown coil visibly thickens and the left reel's dark coil visibly thins; the taut brown strand along the BOTTOM edge of the shell travels steadily left to right through the central bottom window, staying one straight taut line between the two corner guide rollers, never sagging, never arcing between hubs; tiny 1 percent wrist click jolts at 2.0 s and 4.2 s.
Frozen: both hands' grip, the cassette shell position and tilt, the tablecloth, the flowers, the carpet edge; camera fully static, no zoom, no pan.
Never: pencil leaving the teeth or changing grip; face entering frame; a second tape line; sag or arc of the tape; reel sizes jumping; text, letters, digits, logos, watermark, signature, 3D, gloss, vector smoothness, Pixar, cat, adults, new objects, warped bodies, frame jitter, sudden zooms, lighting changes, alpha channel, black bars.
Output: vertical 9:16 1080x1920, 24-25 fps, SILENT mp4 with NO audio track and NO watermark, duration about 6.4 s.
