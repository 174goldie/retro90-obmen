# 63. Промт GPT 62 для кадра 07 ДОПУЩЕН в работу (1950 символов, лимит 2000 соблюдён)

Дата: 15.12. Счётчик сверен программно: заявлено 1950 = факт 1950.

## Проверка по задаче 61 — всё на месте
1. Покачивание: vertical only, amplitude 1.5–2% of frame height, period 1.9 s, four complete cycles; голова кивает с небольшой задержкой после каждого качка.
2. Лицо: eyes remain CLOSED throughout; улыбка и щель от недостающего верхнего переднего зуба без изменений; никакой анимации рта/щёк/формы лица.
3. Плеер: катушка за окном вращается медленно и ровно в воспроизведении; нить натянута и визуально неподвижна; кассета в плеере не скользит и не качается; провод наушников закреплён с обоих концов и не движется.
4. Камера ПОЛНОСТЬЮ неподвижна (no push-in, pan, zoom or shake) — push-in добавим на монтаже.
5. Заморозки: корпус плеера, открытые детали, четыре ключа, одна тусклая красная точка (never glows, blinks or changes brightness), наушники, свитер с кремовыми полосами, кисти, скатерть, ковёр, фон; дышит только зерно бумаги.
6. Негативы полные (открытие глаз, морфинг лица/зуба, сползание наушников, провод, движение кассеты кроме катушки, провисание нити, второй индикатор, текст/логотипы/знаки, 3D/глянец/вектор/Pixar, кот/взрослые/новые предметы, искажения тела, дрожь, зум, свет, альфа, чёрные поля).
7. Выход: 9:16 1080×1920, 24–25 fps, silent, ~7.6 s.

## Решение
Промт 62 выдан владельцу блоком для Hailuo вместе с 07.png. Один клип за шаг. Приёмка Arena: покачивание ровное с периодом ~1.9 s и амплитудой 1.5–2%, голова с фазовой задержкой, глаза закрыты и улыбка с щелью неизменны во всех контрольных кадрах, катушка за окном вращается, нить натянута, плеер и точка недвижимы (целевой MSE региона < 100), камера стоит, без звука, холст ±0.002. После PASS — все четыре клипа готовы, собираю v1 по команде владельца.

---

## PROMPT (файл 62, 1950 символов) — дословно

Image-to-video from approved vertical frame 07. Preserve the exact hand-drawn 2D watercolor on grainy paper, thin uneven ink, muted ochre, brick red, cream and dusty turquoise; 1994 post-Soviet apartment. Keep Mishka's exact face, proportions, clothing and all object shapes identical; zero style drift.

ONE gentle rhythmic motion, 0–7.6 s: Mishka softly bobs to an unheard beat, vertical movement only, amplitude 1.5–2% of frame height, smooth and even, period 1.9 s (four complete cycles). His head gives a small matching nod with a slight delay after each body movement. Eyes remain CLOSED throughout. His satisfied smile and the gap from the missing upper front tooth remain exactly unchanged; no mouth, cheek or facial-shape animation. Keep his hands and seated pose fixed; only the small torso bob and delayed head nod move.

The cassette reel visible through the player's window rotates slowly and steadily in playback. The tape strand stays taut and visually still. Cassette body remains fixed inside the player; no sliding or rocking. Headphone cable stays in its exact position, attached at both ends.

LOCKED: camera, player body, open details, four keys, one dim red indicator dot, headphones, cable, sweater and cream stripes, hands, tablecloth, carpet and background. The red dot never glows, blinks or changes brightness. Camera fully static: no push-in, pan, zoom or shake. Only subtle watercolor paper grain may breathe.

Never: eyes opening; face or tooth morphing; smile changing; headphones slipping; cable stretching, moving or disconnecting; cassette moving except reel rotation; tape strand moving or slackening; indicator glow, blink or extra light; text, letters, digits, logos, watermark; 3D, gloss, vector smoothness, Pixar; cat, adults or new objects; body distortion; frame jitter; zoom; lighting change; alpha channel; black bars.

Output: one vertical 9:16 1080x1920 silent MP4, 24–25 fps, no audio track, about 7.6 s.
