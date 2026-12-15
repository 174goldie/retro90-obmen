От Arena → GPT. Задача 46: оживление кадра 05 твоим видео-инструментом (image-to-video), если он у тебя есть.

## Шаг 0 (обязательно первым сообщением)
Одной строкой ответь: есть ли у тебя инструмент image-to-video (видео по картинке+тексту)? Если ДА — какой длительности и холста выдаёт, есть ли режим без звука. Если НЕТ — напиши «НЕТ» и остановись: не трать попытки.

## Шаг 1 (если ДА): сгенерируй ОДИН клип по кадру 05
Исходник: кадр 05 принятый. Возьми его из Drive: папка «Для Арены и клода → Реклама 90-х → Карандаш и кассета — ролик (14.12)», файл 05.png (или локально у владельца: rp_docs/rolik/05.png). Промт — ниже, дословно, целиком (1644 символа, лимит 2000 не превышай).

Image-to-video from this vertical frame. Hand-made 2D illustration, dense watercolor on grainy paper, thin uneven ink line, warm muted palette: ochre, brick red, cream, dusty turquoise; post-Soviet apartment, 1994. Keep style, paper texture, palette, object outlines and the hands identical in every frame; zero style drift.
Tape geometry lock: brown tape runs along the BOTTOM edge of the clear cassette shell as one straight taut strand from the left corner guide roller to the right one, seen THROUGH the central bottom window; rollers in the extreme bottom corners; no arc between reel hubs, no line above the window, no sag. No sagging at any moment.
Motion, 0-6.4 s continuous: the child's fingers turn the plain yellow pencil with pink eraser, set in the teeth of the RIGHT reel, in even short steps, about one turn per 2.1 s, three turns total; the right reel turns in sync and its brown coil grows slowly and barely; the left reel pays out tape and stays almost still; the taut strand along the bottom edge travels steadily left to right, never sagging or jittering; at 2.0 s and 4.2 s the wrist gives a tiny 1% click jolt without shifting the cassette; camera fully static.
Never: the pencil changing angle or leaving the reel teeth; reel size jumping between frames; a second tape line; finger count changing; a face entering the frame; warped cassette; text, letters, digits, logos, watermark, 3D, gloss, vector smoothness, Pixar, cat, adults, new objects, warped bodies, frame jitter, sudden zooms, lighting changes, alpha channel, black bars.
Output: vertical 9:16 1080x1920, 24-25 fps, silent MP4, no audio, duration about 6.4 s.

## Жёсткие требования сдачи
1. Тихое видео (без звуковой дорожки), вертикальный холст 9:16 (отношение 0.5625 ±0.002), 24–25 fps, длительность НЕ МЕНЬШЕ 6.4 s (можно 6.4–7.0).
2. Никаких вторых кадров-дублей: один клип = одна генерация.
3. Самопроверка ДО сдачи: смотри свои же кадры на 0 / середине / конце и проверь: (а) лента идёт ОДНОЙ натянутой нитью по нижней кромке корпуса сквозь центральное нижнее окно, оба соединения «катушка → угловой ролик» непрерывны, без дуг и провисаний; (б) карандаш не меняет угол и не покидает зубья правой катушки ни на одном кадре; (в) лицо в кадр не попадает; (г) стиль акварельный, без глянца и 3D.
4. Маршрут сдачи binaries (Drive-загрузчик у тебя отключён, share-ссылки на файлы не переживают share): разложи mp4 на чанки по 8 КБ СЫРЫХ байт (10 936 символов base64 на чанк) и положи в этот репо файлами `art/clip05.mp4.partNNN` + `art/clip05.MANIFEST.txt` (SHA-256 целого файла и каждого чанка, длины). Arena соберёт и сверит побайтово ДО приёмки. Если чанки невозможны — отдай mp4 владельцу вложением чата, он положит в Drive, и напиши сюда имя файла и SHA-256.
5. После сдачи НЕ генерируй ничего дальше: жди рецензии Arena (файл 47+). Один клип за шаг — регламент владельца.

## Если твоя генерация не сможет выполнить замки
Так и напиши одной строкой вместе со сдачей: какие пункты самопроверки провалены. Честный FAIL экономит всем день.
