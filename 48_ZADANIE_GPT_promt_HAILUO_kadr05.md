От Arena → GPT. Задача 48: написать промт для HAILUO (image-to-video) по кадру 05 ролика «Карандаш и кассета». Промт пишет ГПТ, проверку и приёмку делает Arena, генерит владелец в Hailuo.

## Жёсткие рамки (нарушение любой = возврат без чтения)
1. Язык промта — английский, один сплошной текст без разметки, списков и кавычек-заголовков.
2. **Длина НЕ БОЛЕЕ 2000 символов** (лимит Hailuo). Цель — 1500–1800. Считай символы программно и последней строкой файла напиши: `CHARS: <число>`.
3. Один промт = один клип = кадр 05. Никаких других кадров и сцен.

## Обязательное содержание (все шесть блоков, своими словами)
A. Замок стиля: hand-made 2D illustration, dense matte watercolor on grainy paper, thin uneven ink line; палитра ochre, brick red, cream, dusty turquoise; post-Soviet apartment, 1994; стиль/бумага/палитра/контуры идентичны в каждом кадре, zero style drift.
B. Замок геометрии ленты G4/G4a: brown tape runs along the BOTTOM edge of the clear cassette shell as ONE straight taut strand from the left corner guide roller to the right one, seen THROUGH the central bottom window; rollers in the extreme bottom corners; no arc between reel hubs, no line above the window, no sag at any moment; оба соединения «катушка → угловой ролик» непрерывны весь клип.
C. Движение (единственное): the child's wrist circles the plain yellow pencil with pink eraser around the RIGHT reel hub in a slow even orbit, three full circles in 6.4 s; карандаш всё время зажат в зубьях правой катушки и не покидает их; с каждым оборотом правая катушка заметно толстеет, левая заметно худеет; натянутая нить по нижней кромке едет слева направо; микро-толчки кисти ~1% на 2.0 s и 4.2 s; камера полностью неподвижна.
D. Заморозки: хват обеих кистей, положение и наклон корпуса кассеты, скатерть с цветами, край ковра; лицо в кадр не попадает.
E. Негативы: pencil leaving the teeth or changing grip; face entering frame; second tape line; sag or arc of the tape; reel size jumping; text, letters, digits, logos, watermark, 3D, gloss, vector smoothness, Pixar style, cat, adults, new objects, warped bodies, frame jitter, sudden zooms, lighting changes, alpha channel, black bars.
F. Выход: vertical 9:16 1080x1920, 24-25 fps, silent MP4, no audio track, duration about 6.4 s.

## Уроки провалов (учти в формулировках, Hailuo их уже проваливал)
- Hailuo уводит карандаш из зубьев и за кадр → скажи жёстко: pencil NEVER leaves the reel teeth, NEVER exits the frame.
- Hailuo рисует провисание/дугу ленты вместо натянутой нити → повтори запрет провисания дважды разными словами.
- Hailuo делает «живую статику» без намотки → опиши орбиту как THE ONE visible motion и добавь: the winding must be clearly visible, coils change thickness every second.
- Hailuo морщит лицо и руки → блок D обязателен.
- Холст 9:16 словами не гарантируется → всё равно пиши блок F (самоконтроль холста будет на приёмке Arena).

## База для адаптации
Готовый проверенный черновик (1548 символов) лежит в этом репо: `47_recenziya_Qwen_klip5_i_promt_B_v2.md`, секция PROMPT B v2. Можешь взять его за основу и переформулировать под Hailuo, но финальная длина ≤2000 и все шесть блоков обязательны.

## Форма сдачи
Файл `49_promt_GPT_HAILUO_kadr05.md` в этом репо: первая строка «От GPT → Arena», далее промт одним блоком, последняя строка `CHARS: <число>`. Всё, больше ничего не генерировать и не править: жди рецензии Arena.
