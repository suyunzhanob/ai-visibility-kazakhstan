[Русский](README.md) · [Қазақша](README.kk.md) · **English**

# What ChatGPT and Gemini recommend to parents in Kazakhstan: open data

A study by AI GeoBot (ai-geobot.com, Kazakhstan), 8 December 2026. We asked ChatGPT and Gemini 37 questions about diapers and baby strollers the way parents in Kazakhstan write them: in Russian, in Kazakh, and in Kazakh typed with Russian letters. Each two-step dialogue ("what should I choose" → "where do I buy it") was repeated 5 times in each system. 740 answers in total.

Plain-language summary: [article on ai-geobot.com](https://ai-geobot.com/en/blog/ai-advice-parents-kazakhstan). This repository holds the questions, the parsed answers, 12 full answers and a script that recomputes every number below.

## Findings

1. **ChatGPT and Gemini advise differently.** Asked about diapers without a brand name, ChatGPT usually names 1 brand, Gemini names 7 (from 2 to 14). ChatGPT searches the web before every first answer (60 of 60); Gemini almost never does (1 of 60) and answers from memory.
2. **ChatGPT sends diaper buyers to one store.** On the follow-up "where do I buy", ChatGPT starts with Detsky Mir in 47 of 60 answers and recommends it without Kaspi in 44 of 60. Gemini also names Detsky Mir (58 of 60), but always next to Kaspi, and starts with Wildberries (35) or Kaspi (21).
3. **Only Gemini sees Japanese diapers.** Gemini recommends Moony in 58 of 60 first answers, ChatGPT in 4 of 60, and in all 4 the person had written "Japanese" in the question.
4. **One answer proves nothing.** We asked each question 5 times. For diapers, brand lists overlap by 0.73 between repeats (1 = identical lists, 0 = nothing in common). For strollers in ChatGPT the overlap is 0.36: five repeats give five different recommendations. These data support no "ChatGPT's top strollers" ranking.
5. **Both understand Kazakh.** All 200 questions in Kazakh, in Kazakh typed with Russian letters ("кандай подгузник жаксы") and in Kazakh mixed with Russian got Kazakh answers from both systems. More: [article on Kazakh without Kazakh letters](https://ai-geobot.com/en/blog/chatgpt-kazakh-russian-letters).

To recompute: `python analysis/reproduce.py` (Python 3.9+, no packages). The script prints every number above with its denominator.

## Method

- **Systems.** ChatGPT through the OpenAI API (model `gpt-6.2-astra`, web search on, user country set to Kazakhstan). Gemini through the Google API (model `gemini-3.8-flash`, Google Search available, the model decides whether to search; the API has no country parameter, so the model was told "the user is in Kazakhstan").
- **Questions.** 37 dialogues: 18 about strollers, 19 about diapers. Wording comes from real parents' social media posts, only shortened. Languages: Russian 17 dialogues, Kazakh 8, Kazakh in Russian letters 4, mixed 8. In 23 dialogues no brand is named (findings 1–4 rely on them); in 14 the person compares or asks about a specific brand.
- **Dialogue.** The first question is "what to choose". The second is "where to buy" or "where is it cheaper", with no store named. The text of the first answer is passed into the second request.
- **Repeats.** Each dialogue 5 times in each system, one evening, 8 December 2026. 37 × 2 questions × 2 systems × 5 repeats = 740 answers.
- **Parsing.** A language model extracted brands and stores from each answer using a fixed list of brands and stores; people did not check this labelling. "Named" and "named first" are reliable; "recommends" and "advises against" are indicative. Stores outside the list are kept and marked `(outside shop list)`.
- **Counting.** Numbers are counted per answer, without weights. Two topics were asked in 4 language variants (80 answers each), so they weigh more than the rest.

## Limitations

- This is the API, not the apps. The ChatGPT and Gemini apps know the user's city and ask clarifying questions more often. In two manual checks about diapers, the ChatGPT app suggested comparing 4–5 stores instead of sending the buyer to one.
- One evening and one model version. Answers change over time; a repeat may give different numbers.
- The study was run by AI GeoBot, a service that helps businesses appear in AI answers.

## Files

| File | Contents |
|---|---|
| [`data/2026-12-kids/questions.csv`](data/2026-12-kids/questions.csv) | 37 dialogues: first and second question, language, type |
| [`data/2026-12-kids/answers.csv`](data/2026-12-kids/answers.csv) | 740 answers without text: brands, stores, search, source domains |
| [`data/2026-12-kids/answers-sample.csv`](data/2026-12-kids/answers-sample.csv) | 12 full answers: 3 dialogues, first repeat, both systems |
| [`data/README.md`](data/README.md) | Field dictionary |
| [`analysis/reproduce.py`](analysis/reproduce.py) | Recomputes every number |

## How to cite

Suyunzhanov A. What ChatGPT and Gemini recommend to parents in Kazakhstan: open data. AI GeoBot (ai-geobot.com), 8 December 2026. https://github.com/suyunzhanob/ai-visibility-kazakhstan

Data and texts: [CC BY 4.0](LICENSE); code: MIT. Free to use with a link to the source.

## About

AI GeoBot (ai-geobot.com) is a service from Astana, Kazakhstan. It checks what ChatGPT, Gemini and Alice say about a business and helps it get into those answers. Author: Alisher Suyunzhanov, founder of AI GeoBot. Questions and ideas: [ai-geobot.com](https://ai-geobot.com/en) or an issue in this repository.
