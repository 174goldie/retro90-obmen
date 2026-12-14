# 43. Рецензия клипа Hailuo №3 (кадр 1, промт A v2) — FAIL. Промт A v3 (минимальное движение)

Дата: 14.12. Файл: Hailuo_…_588908092227035137.mp4, id 1NMYg4-RMz_U-cmmxB-pqWAvOV-Xo4gFp, 5.88 s, 768×1364, 24 fps, без звука.

## Замеры (rp_docs/hailuo_clips/clipN3/, листы sheet_full.png и sheet_cassette.png)
- Старт верный: первый кадр = 01.png, MSE 130. Холст в допуске, звука нет.
- Энергия движения ПОСТОЯННА с t=0: MSE соседних кадров 1117–1177 на каждом окне 0.8 s. По промту 0–1.2 s должно быть почти неподвижно — нет.
- Регионы first→last (MSE): лицо 2347, кассета 3360, плеер 3739, фон 2056. Плывёт ВСЁ, включая то, что вморожено списком FREEZE.
- Push-in: подгонка масштаба first→last = 1.000 при MSE 2837 → камера не едет, движение дают сами объекты.
- Визуально: карандаш на скатерти поворачивается между кадрами; рот/брови меняют форму на 2.4 s и 5.6 s; на 4.0 s глаза закрыты целиком (не одиночное моргание по таймингу, лицо при этом другое); петля к 4.0–5.6 s снова спутана поверх ступиц катушек.

## Вердикт: FAIL (третья попытка клипа 1 с тем же диагнозом — полная перерисовка кадра)

## Что меняем в промте (A v3)
1. Убран push-in и моргание: камере сказано «locked», лицу — «repaint nothing». Меньше одновременных требований — меньше поводов перерисовать.
2. Амплитуда петли снижена с 2–3% до ≤1.5% и затухание к 3.5 s: единственное разрешённое движение стало микроскопическим.
3. Если в интерфейсе Hailuo есть сила движения / motion strength / camera control — выставить МИНИМУМ и camera: none.

## План Б (если v3 тоже FAIL, чтобы не сорвать срок публикации)
Клип 1 собираем на монтаже как «живую статику»: медленный push-in 3% по неподвижному 01.png за 6.6 s (тот же зрительный эффект камеры) + дыхание бумаги; петля остаётся нарисованной провисшей, как в принятом кадре. Это гарантированный PASS по картинке, хронометраж не едет. Решение за владельцем.

---

## PROMPT A v3 — CLIP 1 (source image: 01.png) — 6.6 s — 1415 chars

Image-to-video from this vertical frame. This is a locked finished watercolor painting: hand-made 2D illustration, dense watercolor on grainy paper, thin uneven ink line, palette ochre, brick red, cream, dusty turquoise. Repaint NOTHING. Every part of the boy, his face and open mouth with the missing upper front tooth, his hair, hands, sweater, the cassette with its two reels and slack brown loop, the open player with lid, keys and dim red dot, the pencil, tablecloth, wallpaper, carpet and lamp must stay exactly as in the first frame for the whole clip. Camera locked: no zoom, no pan, no shake.
The only change in the whole clip: the slack brown tape loop hanging inside the cassette sways like a slow pendulum by at most 1.5 percent of frame height, two gentle swings that decay to rest within the first 3.5 seconds; after that everything is perfectly still except the watercolor paper grain breathing almost invisibly.
Never: any face change, blinking, mouth movement; any hand, finger, cassette, player, pencil or background movement; the loop touching or wrapping the reel hubs; a second tape line; new objects; text, letters, digits, logos, watermark, 3D, gloss, vector smoothness, Pixar style, cat, adults, second indicator light, warped bodies, frame jitter, zoom, pan, lighting change, alpha channel, black bars.
Output: vertical 9:16 1080x1920, 24-25 fps, silent MP4, no audio, duration about 6.6 s.
