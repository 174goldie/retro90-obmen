# 59. Промт GPT 58 для кадра 06 ДОПУЩЕН в работу (1888 символов, лимит 2000 соблюдён)

Дата: 15.12. Счётчик сверен программно: заявлено 1904, факт 1888.

## Проверка правок из задачи 57 — все на месте
1. Фраза про «минимальный поворот кисти» убрана; вместо неё «the hand AND yellow pencil travel together in a clearly visible circular orbit… exactly two full circles».
2. Орбита расписана по часовым направлениям: 0 s — 3 часа, 1.2 s — 12, 2.5 s — 9, 3.7 s — 6, 5.0 s — снова 3.
3. Намотка: «every quarter-circle RIGHT coil visibly thickens and LEFT coil visibly thins; thickness changes continuously; LEFT coil NEVER gains tape».
4. Нить: «one brown strand visibly travels left to right along the BOTTOM edge THROUGH the central bottom window», оба соединения непрерывны, без провисаний/дуг/линии над окном.
5. Заморозки плеера (корпус, крышка, четыре ключа, тусклая точка без свечения и мигания, без вибрации стола и рук у плеера), кассеты, скатерти, ковра, фона и камеры — сохранены из 53.
6. Негативы и выход (9:16 1080×1920, 24–25 fps, silent, ~5.0 s) — на месте.

## Решение
Промт 58 выдан владельцу блоком для Hailuo вместе с 06.png. Один клип за шаг. Приёмка Arena: орбита видна покадрово (направление карандаша меняется по часам), правая катушка толстеет / левая худеет непрерывно, нить едет, плеер недвижим (целевой MSE региона < 100), без звука, холст ±0.002. После PASS — задача GPT на кадр 7.

---

## PROMPT (файл 58, 1888 символов) — дословно

Image-to-video from approved vertical frame 06. Preserve exact hand-drawn 2D watercolor on grainy paper, thin uneven ink, muted ochre, brick red, cream, dusty turquoise; 1994 post-Soviet apartment. No style drift.

ONE motion, 0–5.0 s: the hand AND yellow pencil with pink eraser travel together in a clearly visible circular orbit around the RIGHT reel hub, exactly two full circles. Pencil direction: 0 s right (3 o'clock), 1.2 s up (12), 2.5 s left (9), 3.7 s down (6), 5.0 s right (3) again. Fingers stay wrapped around pencil; pencil stays in RIGHT reel teeth throughout: NEVER leaves teeth or exits frame. RIGHT reel rotates in sync. Every quarter-circle, RIGHT brown coil visibly thickens and LEFT coil visibly thins; thickness changes continuously. LEFT coil NEVER gains tape. One brown strand visibly travels left to right along the cassette BOTTOM edge THROUGH the central bottom window. Both reel-to-roller connections remain continuous. Strand stays one straight taut line: NEVER sags or slackens; no arc between hubs or line above window.

Freeze cassette position and tilt, floral tablecloth, carpet edge, player, open lid, four smooth keys, dim red indicator, table and background. Player and indicator NEVER move, glow, blink or change brightness. No table vibration, motor tremor or hands near player. Face never enters frame. Camera fully static: no pan, zoom or shake. Only paper grain may breathe.

Never: pencil leaving teeth; face; player or key movement; indicator change; table vibration; hands near player; extra tape strand; sagging, slack or arcing tape; broken reel connection; sudden coil jumps; text, letters, digits, logos, watermark; 3D, gloss, vector, Pixar; cat, adults, new objects; warped hands or bodies; jitter, zoom, lighting change, alpha channel, black bars.

Output: one vertical 9:16 1080x1920 silent MP4, 24–25 fps, no audio track, about 5.0 s.
