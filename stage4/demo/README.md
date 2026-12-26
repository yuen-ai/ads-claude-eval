# Easy Read assistant demo page

The files behind the demo page hosted on claude.ai, as of 19 December 2026. The page is a proof of concept and is not maintained.

- `index.html`: the page. Ask, Examples and Review (owner only) tabs.
- `materials/`: what the page sends to Claude, copied unchanged from `stage4/`:
  - `prompt_v0.6.txt`: the code block from `Easy_Read_Assistant_Prompt_v0.6.md`
  - `approved_key_points_v1.0.md`
  - `approved_glossary_v1.4.md`
  - `source_document_text.txt`: the page sends the text from the `[Page 1]` marker onwards
  - `examples.json`: six graded answers from the 19 December 2026 test runs, shown in the Examples tab

## How the demo differs from the tested setup

1. The page asks for one extra JSON field, `question_for_log`: the question with personal details removed (rule P5).
2. A Claude page can't send a separate system prompt, so the prompt and materials go in the first user message, in the same order as the tests.
3. Follow-up questions continue the conversation. The tests covered single questions only.
4. Logging works only for the owner and Editors. Other viewers can ask questions, but nothing is recorded, and the page tells them so.

Other viewers outside the owner's organisation don't get Speak (dictation) or Read aloud.
