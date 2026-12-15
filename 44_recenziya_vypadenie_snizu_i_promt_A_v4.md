# 44. Рецензия клипа «a_должна_выпадать_снизу» (18 s) + PROMPT A v4: лента выпадает СНИЗУ

Дата: 15.12. Файл: a_должна_выпадать_снизу.mp4, id 1LBfhC9mRP0CLazj9M3qmkp3UEZ0KVqE-, 18.03 s, 720×1280 (ровно 9:16), 24 fps, **есть звуковая дорожка aac**.
Замеры/листы: rp_docs/hailuo_clips/clipN4/ (sheet_full.png, sheet_zoom_exit.png). Старт = кадр 01 (MSE 893 на 360×640).

## Что получилось хорошо
- Сама идея читается: лента сматывается с катушек и сваливается клубком на плеер и скатерть, куча растёт непрерывно и правдоподобно, движение без рывков.
- Холст ровно 9:16, стиль и палитра в целом удержаны, второго индикатора нет, текста нет.

## Что менять (правка владельца: лента должна выпадать СНИЗУ)
1. **Точка выхода ленты.** Сейчас нить выползает из ЛЕВОГО угла/бока корпуса (видно на t=1–3 s в sheet_zoom_exit.png) и висит сбоку. Должна выходить из НИЖНЕЙ кромки — через центральное нижнее окно лентопротяжки между двумя угловыми роликами — и свисать отвесно вниз (это же наша геометрия G4/G4a).
2. **Лицо.** К t=3–6 s рот превращается в крик, брови/глаза другие; к t=17 s лицо снова иное. Лицо вморожено: грустный открытый рот с щелью, без крика.
3. **Лента глянцевая.** Клубок выглядит как блестящая 3D-лента (блики полосами) — нужна матовая акварельная лента без бликов.
4. **Плеер поплыл.** Ключей стало ПЯТЬ (t≥3 s), красная точка к t=5–6 s разгорается в светящийся индикатор; угол крышки меняется. Замок: четыре гладких ключа, одна тусклая точка, никогда не светится.
5. **Звук и хронометраж.** Дорожка aac есть — клипы сдаём БЕЗ звука (озвучка своя, R1–R8). 18 s против слота 6.6 s: после PASS по картинке беру нужный отрезок/тяну хвост, но не наоборот.
6. К t=17 s кассета пустая в одной руке, поза другая — за пределом слота не критично, но в промте катушки обязаны терять ленту равномерно, а руки стоять.

## Вердикт: FAIL по пунктам 1–5, идея принята. Перегенерировать по PROMPT A v4.

---

## PROMPT A v4 — CLIP 1 (source image: 01.png) — 6.6 s — 1782 chars

Image-to-video from this vertical frame. Hand-made 2D illustration, dense MATTE watercolor on grainy paper, thin uneven ink line, palette ochre, brick red, cream, dusty turquoise; post-Soviet apartment, 1994. Keep style, paper grain, palette and all outlines identical every frame; zero style drift; the brown tape must stay matte watercolor, never glossy, never a 3D ribbon.
Story of the clip: the cassette in the boy's hands is chewed: its brown magnetic tape unwinds from both reels and spills OUT OF THE BOTTOM EDGE of the clear shell, leaving through the central bottom window of the tape path, between the two corner guide rollers; the strand hangs straight down from the bottom edge and piles in a loose matte tangle onto the open player and the tablecloth below; the pile grows slowly and evenly through the whole clip; both reel coils shrink as the tape leaves; the shell, the corner rollers and the boy's hands keep their exact places.
Frozen: the boy's sad face with the open mouth and one missing upper front tooth, no shouting and no expression change; his hair, sweater, both hands; the cassette position and tilt; the open player with its lid, FOUR keys and the single dim red dot, never glowing or blinking; the yellow pencil, tablecloth, wallpaper, carpet, lamp. Camera locked: no zoom, no pan, no shake.
Never: tape exiting from the left or right side or through the front window; glossy or metallic ribbon; face morph; shouting mouth; hands or cassette moving; a fifth key; a second indicator light; text, letters, digits, logos, watermark, 3D, vector smoothness, Pixar, cat, adults, new objects, frame jitter, sudden zooms, lighting changes, alpha channel, black bars.
Output: vertical 9:16 1080x1920, 24-25 fps, silent MP4, no audio track, duration about 6.6 s.
