# 42. Рецензия двух клипов Hailuo (кадр 1) — ОБА FAIL + исправленный PROMPT A v2 (1705 символов)

Дата: 14.12. Проверка по регламенту: приёмка клипа ДО монтажа, один клип за шаг.

## Что прилетело в «Для Арены и клода» (верхний уровень)
| файл | id | длит. | холст | fps | звук |
|---|---|---|---|---|---|
| Hailuo_…_provid_588904266572996611.mp4 (по старому промту из файла 40) | 1BzER2pd6qtnhljrPu-YNGYcnG0nkFd0u | 5.88 s | 768×1364 (0.5631, в допуске ±0.002) | 24 | нет |
| Hailuo_…_this verti_588905785452113924.mp4 (по промту A из файла 41) | 1qrRLhzTJfcUNiuTns9uQui083fwpzDnr | 5.88 s | 768×1364 | 24 | нет |

Идентификация: первый кадр обоих совпадает с 01.png (MSE ~190; до следующего ближайшего кадра ~4000) → обе попытки = клип 1.

## Вердикт: ОБА FAIL
Общие провалы (видны на листах sheet_clipN1.png / sheet_clipN2.png в rp_docs/hailuo_clips/):
1. **Морфинг лица.** К 2.94 s и 5.86 s рот/брови/глаза другие (в N1 открытый рот с щелью превращается в нахмуренный закрытый; в N2 рот и глаза дважды меняют форму). Промт запрещает морфинг лица.
2. **Кассета и руки не заморожены.** Кассета поворачивается/наклоняется в руках, кисти переставляются. Промт: рука и кассета неподвижны.
3. **Петля запуталась.** К середине/концу провисшая петля превращается в спутанный «восьмёрочный» клубок ПОВЕРХ ступиц катушек. Промт: петля — одна провисающая нить, никогда не касается катушек.
4. **Движения по таймлайну нет вместо требуемого.** Замер масштаба first→mid/last: наилучшая подгонка = масштаб 1.0 при MSE 2858–4286 (для сравнения: разница ДРУГИХ кадров раскадровки ~4000). То есть камера не сделала плавный push-in 3%, а объекты поплыли сами по себе.
5. Длительность 5.88 s против слота 6.6 s (−0.72 s): лечится замедлением хвоста на ~12% (в допуске 10–15%), но только после PASS по картинке.

Что было хорошо: старт верный (MSE ~190 к 01.png), холст в допуске, звука нет, стиль/палитра/бумага удержаны, второй индикатор не появился, текста нет.

## Решение
Клип 1 перегенерировать по PROMPT A v2 ниже (усилены заморозки и запрет запутывания петли). B/C/D не меняются (файл 41). После PASS клипа 1 — следующий шаг: клип 5.

---

## PROMPT A v2 — CLIP 1 (source image: 01.png) — 6.6 s — 1705 chars

Image-to-video from this vertical frame. Hand-made 2D illustration, dense watercolor on grainy paper, thin uneven ink line, warm muted palette: ochre, brick red, cream, dusty turquoise; post-Soviet apartment, 1994. Keep style, paper texture, palette and every outline identical in every frame; zero style drift.
ABSOLUTE FREEZE for the WHOLE clip: the boy's head, hair, face and mouth (sad open mouth with one missing upper front tooth), both hands and fingers, the turquoise sweater with cream stripes, the cassette shell with its two reels, the open player with its lid, four keys and single dim red dot, the yellow pencil on the tablecloth, wallpaper, carpet and lamp all stay EXACTLY where they are in the first frame: no rotation, no tilt, no repositioning, no morphing, no new objects.
The ONLY allowed motion: 0-1.2 s nothing moves but the paper grain breathing; 1.2-3.6 s the single slack brown tape loop hanging inside the cassette sways like a pendulum, amplitude at most 2-3% of frame height, two slow swings decaying to rest; the loop stays one hanging strand, it NEVER touches, wraps or tangles around the reel hubs and never leaves the shell; 3.6-6.0 s a very slow smooth 3% push-in toward the cassette; one single blink of the dot eyes around 4.5 s.
Never: face or mouth changing; eyes moving other than that one blink; cassette or hands moving; the loop tangling over the reels; a second tape line; text, letters, digits, logos, watermark, 3D, gloss, vector smoothness, Pixar, cat, adults, second indicator light, warped bodies, frame jitter, sudden zooms, lighting changes, alpha channel, black bars.
Output: vertical 9:16 1080x1920, 24-25 fps, silent MP4, no audio, duration about 6.6 s.
