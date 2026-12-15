# 55. Рецензия промтов GPT для кадра 06 (файлы 53 и 54): в работу идёт 53, 54 — запасной

Дата: 15.12. Счётчики сверены программно: 53 = 1964 символа (заявлено 1980), 54 = 1923 (заявлено 1939). Оба ≤2000 — лимит Hailuo соблюдён.

## Почему в работу 53
- Повторяет структуру и формулировки промта 49, по которому владелец УТВЕРДИЛ клип 5: «wrist circles the pencil around the RIGHT reel hub» + «winding clearly visible and continuous». Это доказанная связка: она дала видимую намотку.
- Все шесть обязательных блоков на месте: замок стиля; геометрия G4/G4a (нить по нижней кромке сквозь центральное нижнее окно, между угловыми роликами, оба соединения непрерывны, без провисаний/дуг/линии над окном); движение (два оборота за 5.0 s, правая катушка толстеет, левая худеет, нить едет); заморозки (хват кистей кроме минимального поворота, кассета, скатерть, ковёр; плеер абсолютно недвижим: корпус, крышка, четыре ключа, тусклая точка не светится и не мигает; без вибрации стола и рук у плеера; лица нет; камера стоит; дышит зерно бумаги); негативы (включая движение плеера и индикатора); выход 9:16 1080×1920 silent 24–25 fps ~5.0 s.

## Почему 54 не основной
Гипер-замок «hand visually fixed, rotation only at pencil/reel contact, no wrist translation» физически противоречит орбите карандаша и с высокой вероятностью даст «живую статику» без видимой намотки — тот же провал, что у Qwen. Держим как запасной: если 53 поплывёт по корпусу кассеты, следующий дубль гоняем по 54.

## Решение
Промт 53 выдан владельцу блоком для копирования в Hailuo вместе с 06.png. Один клип за шаг; приёмка Arena до монтажа: два оборота видны, катушки меняют толщину, нить натянута и непрерывна, плеер недвижим, без звука, холст в допуске ±0.002.

---

## PROMPT (файл 53, 1964 символа) — дословно

Image-to-video from approved vertical frame 06. Preserve hand-drawn 2D watercolor on grainy paper, thin uneven ink, muted ochre, brick red, cream and dusty turquoise; 1994 post-Soviet apartment. Keep style and shapes identical; zero style drift.

ONE motion, 0–5.0 s: the child's wrist slowly turns the yellow pencil with pink eraser around the RIGHT reel hub, exactly two full circles. Pencil stays in the RIGHT reel teeth at all times: NEVER leaves the teeth or exits frame. RIGHT reel rotates in sync; its brown coil visibly thickens as the LEFT coil visibly thins. Winding stays clearly visible and continuous. One brown tape strand moves steadily left to right along the cassette's BOTTOM edge, THROUGH the central bottom window, between the two extreme bottom-corner guide rollers. Both reel-to-roller connections remain continuous. Tape is always one straight, taut line: NEVER sags or slackens; no arc between hubs and no line above the window.

Freeze both hands' grip except the minimal wrist turn; freeze cassette position and tilt, floral tablecloth and carpet edge. Portable player is ABSOLUTELY STILL: body, open lid, four smooth keys and one dim red indicator dot do not move. Dot does NOT brighten, glow or blink. No table vibration, motor tremor or hands near player. Face never enters frame. Camera fully static: no pan, zoom or shake. Only paper grain may breathe.

Never: pencil leaving teeth or changing grip; face; player, lid or key movement; indicator glow, blink or brightness change; table vibration; motor tremor; hands near player; second tape strand; sagging, slack or arcing tape; broken reel-to-roller connection; sudden reel-size jumps; text, letters, digits, logos, watermark or signature; 3D, gloss, vector smoothness, Pixar; cat, adults or new objects; warped hands or bodies; frame jitter; zoom; lighting change; alpha channel; black bars.

Output: one vertical 9:16 1080x1920 silent MP4, 24–25 fps, no audio track, about 5.0 s.
