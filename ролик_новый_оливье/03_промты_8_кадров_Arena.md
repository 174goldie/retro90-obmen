# 03 — ПРОМТЫ 8 КАДРОВ «НЕ ТРОГАЙ ОЛИВЬЕ!» (Arena). Генерировать по одному, как есть.

От: Arena, 25.12.2026.
Основание: GPT №102 (TOP-1); сценарий `01_сценарий_Arena.md` и раскадровка `02_…md` утверждены владельцем словом «Класс» 25.12.2026 в чате Arena (схема GPT №102 §4: сценарий сегодня, кадры по одному за цикл с показом владельцу).
Статус: промты на кадры. Озвучка, клипы/Hailuo, монтаж, субтитры, рендер, публикация НЕ разрешены и не начинаются.

## Инструкция (как файл 06 Диалапа, роли по закрытию Диалапа)
1. Каждый промт ниже — ОТДЕЛЬНЫЙ вызов генерации = ОДНО изображение. Ничего не переписывать и не сокращать при генерации кадра 1; для следующих кадров текст берётся отсюда же после приёмки предыдущего.
2. Формат: PNG, точное вертикальное 9:16, без альфа-канала. Не коллаж. Один файл на промт, без пачки и дублей.
3. Генерация СТРОГО ПО ОДНОМУ КАДРУ: кадр N генерируется только после QA GPT и приёмки владельцем кадра N-1 (схема №102). Клиповые кадры (1, 4, 5, 7, 8): движение начато на половине пути, над ним оставлен воздух; статики (2, 3, 6): центральная ось для медленного наезда.
4. Доставка PNG: Drive «Реклама 90-х» → папка «Не трогай оливье (25.12)» + манифест в обмене (имя, SHA-256, размер, Drive id). QA-JPG — в `ролик_новый_оливье/qa/` этого репозитория. PNG в репозиторий не коммитим (прецедент Диалапа: в репо QA-JPG, оригиналы на Drive).
5. Никакого публичного текста в кадрах: все надписи ролика — монтажные слои позже.

## Замки персонажей (входят в промты дословно, где персонаж виден)
- МИШКА: «Mishka, 7 years old, round child's face, short messy dark-brown hair, dot eyes, rosy cheeks, missing one upper front tooth visible only with an open mouth (mouth closed in this frame), oversized turquoise sweater with wide cream stripes, grey knee shorts, grey socks.»
- МАМА (частично, крупного лица нет): «the mother is seen only from behind or in side profile, dark hair in a bun, home dress with an apron; her face is never in close-up, only her hands, apron and silhouette are clear.»
- СТИЛЬ (дословно во все 8 промтов): «Handmade 2D illustration, vertical 9:16 portrait frame, dense textured painting: watercolor washes on grainy paper, thin uneven ink line; warm muted palette of ochre, brick red, cream and dusty turquoise; post-Soviet apartment interior, late 1990s. No 3D, no gloss, no vector smoothness, no Pixar style; no words, letters, numbers, logos or watermarks anywhere in the frame.»

---
### ПРОМТ 1/8 — Сцена 1: хук «Ложка у плёнки» (КЛИП, ~4 с; версия 5: советский холодильник по слову владельца «холодильник не советский» про v4; стиль v2 сохранён; v1 — полка наружу, v2 — маленький холодильник, v3 — стиль не тот, v4 — современный холодильник)
```text
Handmade 2D illustration, vertical 9:16 portrait frame, dense textured painting: watercolor washes on grainy paper, thin uneven ink line; warm muted palette of ochre, brick red, cream and dusty turquoise; post-Soviet apartment interior, late 1990s. No 3D, no gloss, no vector smoothness, no Pixar style; no words, letters, numbers, logos or watermarks anywhere in the frame. Style lock: exactly the handmade style of reference frame kadr_01_v2. Camera stepped back showing one whole OLD SOVIET single-door refrigerator of the late USSR period still in use in the 1990s (old Minsk/ZIL type): tall narrow cream-yellowed enamel body, rounded corners, ONE flat door with a long chrome side handle, door open toward the viewer at the right edge, no logo, no display, no control panel. Inside the single chamber: simple flat shelves and a small freezer compartment with a flap door at the top inside. NOT a modern fridge: no separate top-freezer door, no side-by-side doors, no plastic egg trays, no tetra-pak carton, no digital panel. On a wide solid internal shelf spanning wall to wall inside the walls, nothing protruding out, sits a normal enamel bowl with a blue rim, about one third of the fridge width, filled with Olivier salad (potato, carrot, egg, peas dice) under smooth transparent cling film; blank unlabeled jars with contents beside the bowl. From the bottom foreground a child's hand with a tablespoon reaches halfway toward the bowl; turquoise sweater cuff with a wide cream stripe; spoon has not touched the film or the salad. Pale cold fridge light, warm kitchen edges. No text anywhere.













```
### ПРОМТ 2/8 — Сцена 2: «Тридцатого» (СТАТИКА + наезд, ~5 с; R2; редактура с референсом принятого кадра 1 v5; замки ГПТ №110: мама только со спины — один пучок/фартук во всех кадрах, Мишка рот закрыт, ноль текста на банках)
```text
Handmade 2D illustration, vertical 9:16 portrait frame, dense textured painting: watercolor washes on grainy paper, thin uneven ink line; warm muted palette of ochre, brick red, cream and dusty turquoise; post-Soviet apartment interior, late 1990s. No 3D, no gloss, no vector smoothness, no Pixar style; no words, letters, numbers, logos or watermarks anywhere in the frame. Style lock: exactly the handmade style of accepted frame 1 v5. Medium shot with depth in a post-Soviet kitchen, daytime of December 30: the mother seen only from behind at a simple wooden table, dark hair in a bun, home dress with an apron, her face never visible, both hands finishing covering a large enamel bowl with a blue rim filled with Olivier salad with transparent cling film, smoothing the film over the bowl. On the table beside the bowl a roll of transparent cling film and a few blank unlabeled jars. In the doorway in the background Mishka, 7 years old, round child's face, short messy dark-brown hair, dot eyes, rosy cheeks, mouth closed, oversized turquoise sweater with wide cream stripes, grey knee shorts, grey socks, hands hidden behind his back, watching the bowl. Paper snowflakes on the window at the frame edge, no Christmas tree yet, depth composition mother, bowl, boy in doorway. No text anywhere.












```
### ПРОМТ 3/8 — Сцена 3: «Печать» (СТАТИКА + наезд, ~5 с; R3; v2 — одна сцена, v1 само-отклонён: диптих из двух панелей; мама только руки/фартук сверху, Мишка палец «ждём», рот закрыт)
```text
Handmade 2D illustration, vertical 9:16 portrait frame, dense textured painting: watercolor washes on grainy paper, thin uneven ink line; warm muted palette of ochre, brick red, cream and dusty turquoise; post-Soviet apartment interior, late 1990s. No 3D, no gloss, no vector smoothness, no Pixar style; no words, letters, numbers, logos or watermarks anywhere in the frame. ONE single continuous scene in one kitchen space, NOT a split-screen, no diptych, no two panels, no collage, no separate scenes. Medium close-up at a wooden kitchen table: the mother's hands only, entering from the top of the frame (brown dress sleeves and a cream floral-patterned apron visible at the top edge, her head and face out of the frame), stretch transparent cling film across a large enamel bowl with a blue rim filled with Olivier salad; the film covers half of the bowl and its edges hang down over the sides. At the same table, at the side in three-quarter view, Mishka, 7 years old, round child's face, short messy dark-brown hair, dot eyes, rosy cheeks, mouth closed, oversized turquoise sweater with wide cream stripes, looks at the film with his dot eyes directed at the bowl, one index finger raised up in a waiting gesture. The bowl is the visual center with free space above it for a slow push-in. Single continuous scene only, no text anywhere.











```
### ПРОМТ 4/8 — Сцена 4: «Охрана холодильника» (КЛИП, ~5 с; R4; v3 — во весь кадр, ложки в кадре нет; v1 само-отклонён: ложка видна+взгляд от холодильника+второй табурет; v2 само-отклонён: белая рамка-поля)
```text
Handmade 2D illustration filling the entire frame edge to edge, full-bleed, no border or margin. Vertical 9:16, dense textured painting: watercolor washes on grainy paper, thin uneven ink line; warm muted palette of ochre, brick red, cream and dusty turquoise darkened for night; post-Soviet kitchen, late 1990s. No 3D, no gloss, no vector smoothness; no words, letters, numbers, logos or watermarks. ONE single continuous scene, side-by-side in profile. Night, half-dark kitchen, dim warm light from under a door at the far edge. LEFT: a closed old Soviet single-door cream refrigerator (tall narrow cream-yellowed enamel, rounded corners, one flat door, long chrome side handle, no logo/display/modern features). RIGHT: opposite it Mishka (7, round face in profile, messy dark-brown hair, dot eye, rosy cheek, mouth closed, stern expression, turquoise sweater with wide cream stripes, grey knee shorts and socks) sits perfectly straight on ONE low wooden stool FACING LEFT toward the fridge, strict gaze on the fridge door. Front hand folded on his knee; other hand halfway slipped behind his back, empty fingers, nothing in hand. NO spoon anywhere in the frame, no second stool. Quiet guarding mood, full-bleed, no text.










```
### ПРОМТ 5/8 — Сцена 5: «За секунду до преступления» (КЛИП, ~6 с; R5; v7 — цепочка редактур v4→v6→v7 по ТЗ ГПТ №120 и отзыву владельца 26.12 «ложка как будто обрезанная. пленка сама поднялась?»; v5 отклонена владельцем, v6 само-отклонена (вершина отворота над центром миски); ложка цельная без изменений, вершина отворота точно на кончике ложки у ближнего бортика)
```text
Edit chain v4 -> v6 -> v7, ONE change at the final step: reshape only the raised cling-film flap. Keep the whole tablespoon exactly unchanged (oval bowl against the front wall of the enamel bowl at the near front rim, handle continuous down to the child's fingers), keep the open old Soviet single-door cream refrigerator, the blue-rim enamel bowl in the center, the child's turquoise cuff with cream stripe in the lower-center, exactly ONE mother's hand with a brown sleeve from the top-left gently covering the child's wrist in the lower-center, the same jars and shelves, the same light, handmade watercolor style and 9:16 frame. Final change: the apex of the raised film flap is lowered and shifted to sit EXACTLY on the top tip of the spoon oval at the front rim, on the same vertical line as the spoon handle; the spoon tip visibly supports the film from underneath at the flap's highest point, the film is bent over the tip with a small contact shadow. The raised flap is small (about one quarter of the bowl width) at the front rim, not a tent over the salad center; Olivier salad is visible in the narrow gap under the lifted film at the front rim; the spoon stays outside the salad; the rest of the film lies flat. One single continuous scene, full-bleed, no faces, no text anywhere. (Per GPT 120 TZ plus owner correction 26.12: v5 rejected by owner - spoon looked truncated, film lifted by itself; v6 self-rejected - flap apex still over bowl center.)







```
### ПРОМТ 6/8 — Сцена 6: «Считал горошек» (СТАТИКА + наезд, ~5 с; R6; v12 — редактура Мишки по замечанию владельца 27.12 «мишка другой»: перерисован под мальчика-референс кадра 2 (маленькое овальное лицо, мелкие черты, одна широкая полоса на груди, обычная горловина); миска целиком в кадре по FAIL ГПТ №129 (v7 обрезана краем, пропорции/действие/часы PASS); v5 «потолстел» и v6 «повзрослел» сняты; часы — полностью пустой циферблат, только стрелки)
```text
ONE single continuous vertical 9:16 handmade watercolor scene, full-bleed to all edges, no border, no collage, no diptych: grainy paper texture, thin uneven ink line, warm muted palette of ochre, brick red, cream and dusty turquoise, post-Soviet apartment interior of the late 1990s, dim evening of December 31; no 3D, no gloss, no vector smoothness. Zero text anywhere: no words, letters, numbers, logos, labels or watermarks. Medium shot: Mishka, 7 years old, sits at a simple table — round child face, short messy dark-brown hair, dot eyes looking DOWN into a small saucer, rosy chubby cheeks, patient suffering face, mouth CLOSED as one small closed line, no open mouth and no tooth visible, oversized turquoise sweater with wide cream stripes. His hand comes from the sweater sleeve and his raised index finger touches exactly one pea on the saucer, counting it. Before him on the table a small saucer with about six loose green Olivier peas arranged one by one in a separated row, countable, not a pile. Farther on the same table, small in depth, the big white enamel bowl with a blue rim still covered with transparent cling film. On the wall at the very edge of the frame a round wall clock with two hands on a COMPLETELY BLANK dial: absolutely no numerals, no letters, no tick marks, no dots, no symbols of any kind. Clear axis from the saucer to Mishka's face for a slow push-in. No other people, no faces besides Mishka, no text anywhere. (Bowl placement corrected by edit chain v1->v2->v4->v5: bowl moved to the far end of the table, small in background depth, essentially fully inside the frame; v1 big foreground bowl and v3 foreground return self-rejected. V12 character-match edit per owner remark 27.12 (Mishka is different): redrawn to the frame 2 reference boy (small oval face, tiny features, one wide chest stripe, crew neck, slim proportions); bowl fully in frame per GPT 129 and pose/peas/blank clock unchanged from v8.)


```
### ПРОМТ 7/8 — Сцена 7: «Куранты» (КЛИП, ~6 с; R7; v1 — по референсам кадров 6 v12 и 2 (тот же Мишка); руки мамы снимают плёнку на половине движения (плёнка висит, салат спереди открыт), ложка Мишки на полпути к плечу с воздухом сверху; без циферблата с цифрами, календаря и текста «00:00» — полночь гирляндой и реакцией; ножей на столе нет)
```text
ONE single continuous vertical 9:16 handmade watercolor scene, full-bleed, no border/collage/diptych: grainy paper, thin uneven ink line, warm muted ochre/brick/cream/dusty turquoise, post-Soviet late-1990s apartment, festive midnight warmth; no 3D/gloss/vector. Zero text: no words, letters, numbers, logos, clock, calendar or watermarks. Mishka is the exact reference boy (frames 2/6): slim 7-year-old, small oval face, tiny dot eyes, tiny nose, small closed mouth, small rosy cheek marks, short messy dark-brown hair with fringe, turquoise crew-neck sweater with ONE wide cream chest stripe and sleeve bands, slim fit. Medium shot at a festive table: center, big white enamel bowl with blue rim full of Olivier salad; mother's two hands with brown sleeves enter from top (only hands/forearms and cream floral apron edge, NO face) peel transparent cling film off the bowl HALFWAY - film lifted and hanging draped above the back half, front salad exposed, hands gripping the film edge. Lower-left, Mishka in three-quarter view solemnly raises ONE whole tablespoon halfway from table toward his shoulder, spoon upright at chest height, whole spoon visible, free air above it; restrained joy, mouth closed. Warm garland of small soft bulbs on fir branch/wall along top background, no halo rays. No knives/forks on table, no other people, no text anywhere.

```
### ПРОМТ 8/8 — Сцена 8: «Одна ложка в году» (КЛИП, ~5 с; R8; петля в кадр 1; v1 — редактура принятого кадра 1 v5: строго та же композиция/полка/миска/ракурс/масштаб (замок ГПТ №110), плёнка снята комком у края полки, ложка в салате зачерпнула первую ложку на полпути к зрителю)
```text
Edit of accepted frame 1 v5. Keep the EXACT same composition, camera angle and scale: the same open old Soviet single-door cream refrigerator from the front, door open on the right, freezer compartment with flap open at the top, the same shelves with the same plain jars (blank labels, no text), the same white enamel bowl with a blue rim in the center of the middle shelf at the same size and position. Change ONLY the action: the transparent cling film is peeled OFF the bowl (bowl uncovered, Olivier salad fully visible) and lies as a small crumpled transparent bunch folded back at the left edge of the middle shelf beside the bowl. The same child's hand from below in the turquoise sweater cuff with a wide cream stripe holds the whole tablespoon ALREADY INSIDE the salad, scooping the first spoonful: the spoon oval is in the front-center of the salad with a small mound of Olivier on the spoon, lifted halfway out toward the viewer, handle continuous down to the child's fingers, whole spoon fully visible. No faces, no other hands. Same fridge light, handmade watercolor style, grainy paper, 9:16. One single continuous scene, full-bleed, no text anywhere. (Frame 8 closes the loop to frame 1: same fridge/shelf/bowl/hand/spoon, spoon scooped vs empty spoon approaching film in frame 1.)
```

## Самопроверка при сдаче каждого кадра (Arena до показа владельцу и GPT)
1. Холст точное вертикальное 9:16, один файл, PNG без альфы; в кадре ноль букв, цифр, логотипов и псевдотекста.
2. Мишка строго по замку (точечные глаза; зуб — только при открытом рте; бирюзовый свитер с кремовыми полосами); мама — без крупного лица.
3. Клипы 1/4/5/7/8: движение на половине пути, воздух над ним; статики 2/3/6: ось для наезда, без смаза и линий движения.
4. Эпоха конца 90-х: старый холодильник без дисплея, эмалированная миска, бумажные обои; без смартфонов, глянца, брендов, ножей крупно, огня и бенгальских огней.
5. Петля 8→1: та же миска и та же рука с ложкой у края таза/плёнки.
