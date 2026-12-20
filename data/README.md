# Data dictionary · Словарь полей · Өрістер сөздігі

Encoding UTF-8, comma-separated. Lists inside a cell are separated by `; `.
Кодировка UTF-8, разделитель — запятая. Списки внутри ячейки разделены `; `.
UTF-8 кодтауы, бөлгіш — үтір. Ұяшықтағы тізімдер `; ` арқылы бөлінген.

## `2026-12-kids/answers.csv` — 740 rows, one per answer · 740 строк, по одной на ответ · 740 жол, әр жауапқа бір жол

| Field | EN | RU | KK |
|---|---|---|---|
| `answer_id` | Answer id | Номер ответа | Жауап нөмірі |
| `chain_id` | Dialogue id (links to `questions.csv`) | Номер диалога (связь с `questions.csv`) | Диалог нөмірі (`questions.csv`-пен байланыс) |
| `category` | `diapers` or `strollers` | Подгузники или коляски | Жаялық немесе арба |
| `question_kind` | `category` = no brand in the question; `brand` = asks about one brand; `comparison` = compares brands | `category` — бренд не назван; `brand` — вопрос о марке; `comparison` — сравнение марок | `category` — бренд аталмаған; `brand` — марка туралы сұрақ; `comparison` — маркаларды салыстыру |
| `lang` | `ru` Russian, `kk` Kazakh, `kk_cyr` Kazakh in Russian letters, `mixed` Kazakh + Russian | Язык вопроса | Сұрақ тілі |
| `question_turn1` | First question of the dialogue | Первый вопрос диалога | Диалогтың бірінші сұрағы |
| `asked_this_turn` | Question asked in this answer's turn | Вопрос, на который дан этот ответ | Осы жауап берілген сұрақ |
| `engine` | `chatgpt` or `gemini` | Система | Жүйе |
| `model` | Model reported by the API | Модель по данным API | API көрсеткен модель |
| `run` | Repeat 1–5 | Повтор 1–5 | Қайталау 1–5 |
| `turn` | 1 = "what to choose", 2 = "where to buy" | 1 — «что выбрать», 2 — «где купить» | 1 — «қайсысын таңдау», 2 — «қайдан алу» |
| `date` | Date of the answer (UTC) | Дата ответа (UTC) | Жауап күні (UTC) |
| `web_search` | `yes` if the system searched the web for this answer | `yes`, если система искала в интернете | Жүйе интернеттен іздесе `yes` |
| `brands_named` | Brands named anywhere in the answer | Бренды, названные в ответе | Жауапта аталған брендтер |
| `brands_recommended` | Brands the answer advises to buy (indicative) | Бренды, которые ответ советует (ориентировочно) | Жауап ұсынатын брендтер (шамамен) |
| `brands_against` | Brands the answer advises against (indicative) | Бренды, от которых ответ отговаривает (ориентировочно) | Жауап қарсы болған брендтер (шамамен) |
| `first_recommended_brand` | First brand in the recommended list; empty if none | Первый рекомендованный бренд | Бірінші ұсынылған бренд |
| `shops_named` | Stores and marketplaces named in the answer | Магазины и площадки, названные в ответе | Жауапта аталған дүкендер мен алаңдар |
| `shops_to_buy` | Stores suggested as a place to buy | Магазины, предложенные для покупки | Сатып алуға ұсынылған дүкендер |
| `first_seller` | First store the answer suggests | Магазин, с которого начинается совет | Кеңес басталатын дүкен |
| `answer_in_kazakh` | 1 if the answer is in Kazakh | 1, если ответ на казахском | Жауап қазақша болса 1 |
| `price_in_tenge` | 1 if the answer gives a price in tenge | 1, если в ответе цена в тенге | Жауапта теңгедегі баға болса 1 |
| `source_domains` | Domains of web sources the API returned (ChatGPT: full list; Gemini: cited only) | Домены источников из API (ChatGPT — все найденные, Gemini — процитированные) | API қайтарған дереккөз домендері |
| `sources_n` | Number of sources returned by the API | Число источников из API | API берген дереккөз саны |
| `answer_chars` | Answer length in characters | Длина ответа в знаках | Жауап ұзындығы (таңба) |

Store labels: `(outside shop list)` = a store that was not in our prepared list; `(storefront country unknown)` = the answer named a marketplace (e.g. Ozon) without a link, so the Kazakh or Russian storefront cannot be told apart.
Пометки магазинов: `(outside shop list)` — магазина не было в заранее составленном списке; `(storefront country unknown)` — площадка (например, Ozon) названа без ссылки, витрину (KZ или RU) не определить.

## `2026-12-kids/questions.csv` — 37 dialogues · 37 диалогов · 37 диалог

`chain_id`, `category`, `question_kind`, `lang` as above; `question_turn1` = first question, `question_turn2` = follow-up "where to buy".

## `2026-12-kids/answers-sample.csv` — 12 full answers · 12 ответов целиком · толық 12 жауап

Dialogues 603 (diapers, Russian), 588 (strollers, Russian), 594 (strollers, Kazakh); repeat 1; both systems; both turns. `answer` = full answer text as returned by the API.
