# Making public information reliably accessible with AI

**Status: work in progress.** This is a live case study. I update this document as each stage is completed, and the progress log at the end records what changed and when.

*Last updated: 19 December 2026*

---

## Why I'm doing this

Critical public documents are often written in language that many people find hard to follow. Many Australians, including people with intellectual disability, people with low literacy and people who speak English as an additional language, rely on accessible versions such as Easy Read to understand plans and policies that directly affect their lives. But an accessible version is a static, shortened copy of the original, and someone has to decide what gets left out. At the same time, more people now get their answers by asking an AI assistant instead of reading the document. That raises a question I wanted to answer with evidence rather than opinion: **can an AI assistant answer questions about a public document reliably enough to be trusted by the people who most need accessible information?**

I'm using Australia's Disability Strategy 2021–2031 as my test case, because it exists in both a standard summary and an official Easy Read version. That lets me compare how Claude handles the same content written two ways.

## The project at a glance

|Stage|Question it answers|Status|
|-|-|-|
|1. [Reliability evaluation](STAGE1_REPORT.md)|How accurately does Claude answer from the standard and Easy Read versions?|Done (published 7 Dec 2026)|
|2. [Retrieval study](retrieval/WRITEUP.md)|What happens to accuracy, cost and speed when Claude reads only part of a document?|Done (13 Dec 2026)|
|3. Accessible-document reviewer|Can AI flag what an accessible version leaves out, so a person decides?|Concept|
|4. [Grounded Easy Read assistant](stage4/)|Can Claude answer in Easy Read style, under rules set by disability representatives?|In progress|

Each stage came out of a question the previous one raised.

## How I'm building it

I design the evaluations, write the questions and scoring rules, review the results and make the judgement calls. Claude Code writes most of the code under my direction, and I review each change before it's applied. That's the working pattern I'd expect organisations to adopt: people own the decisions and the checking, and AI does the build work.

## Stage 1: How reliable are Claude's responses with the full document?

I wrote 24 questions for the standard summary and 30 for the Easy Read version. They range from simple lookups to harder questions, including ones whose answer isn't in the document at all and ones built on a false assumption. I ran each question several times through the Claude API, and graded the answers with an AI grader against a scoring guide I wrote.

What I found:

* **Prompt wording changed behaviour in ways I didn't expect.** My first prompt led Claude to give bare "not in the document" replies to questions it should have engaged with. Fixing that tripled answer length and made Claude over-detect false assumptions.
* **The grader needed checking too.** I reviewed 57 graded answers by hand and agreed with the grader 88% of the time. The grader showed the same bias it was meant to catch.
* **No leakage.** Claude's Easy Read answers didn't bring in information that only appears in the standard version.
* **The Easy Read version leaves out important content.** Compared with the standard summary, it omits the rights basis of the Strategy and much of the accountability detail. The Easy Read format isn't the problem; the question is who decided to leave those parts out.

That last finding shaped everything after it.

The full Stage 1 write-up, with the method, results and limitations, is in [STAGE1_REPORT.md](STAGE1_REPORT.md).

## Stage 2: What happens when Claude only reads part of the document?

Sending a whole PDF document with every question costs money and time. The common alternative is retrieval: search the document, send only the most relevant pages, and answer from those. I tested the impact of retrieval on the reliability of Claude's responses.

I compared sending the full document, with and without prompt caching, against sending only the three highest-ranked pages, chosen by a keyword search (BM25). I then tried two ways of improving retrieval.

What I found:

* **Sending the whole document gave the most reliable answers.** With caching, the full document answered every question correctly on both versions. Caching cut the full-document cost by about 90%, to around 2 to 3 cents per answer.
* **Retrieval hurt Easy Read far more than the standard version.** With keyword search, 89% of answers on the standard summary were correct, but only 66% on Easy Read. Easy Read spreads each idea across several pages, with a few short sentences and a picture on each. A keyword search has little text to match, and three pages often can't hold a whole answer.
* **The most serious failure is a confident wrong answer.** When the right page wasn't retrieved, Claude sometimes said the document doesn't mention something it does mention. For an Easy Read reader, who is least able to check, that is worse than "I don't know".
* **Better indexing helps, but not enough.** I had Claude write a short description of every page, including which section it belongs to, and searched those descriptions instead of the raw text. A control comparison confirmed the gain came from the descriptions themselves. On Easy Read, correct answers rose from 66% to 78% overall, and from 16 to 28 of the 42 questions that have an answer in the document. That's still well short of the full document.
* **Sending whole sections wouldn't close the gap.** Before spending anything on answers, I checked whether sending each matched page's full section would give Claude the pages it needed. It helped only one question, and it would have doubled the cost per answer. The remaining failures are answers spread over most of the document, and pages the search never finds. So I stopped there.
* **Grading partial answers is hard.** My original grader penalised Claude for accurately saying "the pages I was given don't include this", because the grader could see the whole document. I rewrote the rules, added a second check that quotes the sentence behind each penalty and classifies it against a fixed rule, and tested it against answers I had judged by hand. Depending on the grading rules, the Easy Read retrieval score moved by up to 18 answers out of 90. That sensitivity is a finding in its own right: how you grade can change the conclusion.

**My recommendation.** The documents in this case study are small (the standard summary is 20 pages, about 40,000 tokens; the Easy Read version is 44 pages, about 74,000 tokens), and each question uses only one document. In these circumstances, it was cost-efficient to send the whole document and cache it. Retrieval was faster, about 4.7 seconds against 8.3 on Easy Read, and it can be cheaper when the cache has expired. But I expect people using an Easy Read assistant to ask several questions only minutes apart, so the cache stays warm after the first one, and the cost difference comes to cents per conversation. With differences that small, accuracy should take priority over cost and speed. Retrieval is worth optimising when a document is too large to send whole, or at volumes where those cents add up.

One caveat parked for later testing: my prompt tells Claude to say "The document does not say" when it can't find an answer. With retrieval, that turns "I wasn't given that page" into a false claim about the whole document. Wording like "The pages I was given don't say" would be more honest.

The full Stage 2 write-up is in [retrieval/WRITEUP.md](retrieval/WRITEUP.md).

## Stage 3: A reviewer for accessible documents (concept)

If an accessible version will always leave things out, the omissions should be deliberate. I'm designing a reviewer that compares an accessible version against its source and lists what's missing, so that representatives of the intended readers decide what is left out, instead of it happening by accident.

## Stage 4: A grounded Easy Read assistant (in progress)

Accessible documents assume the target audience will read these documents on their own. However, this one-way experience doesn't allow for follow-up questions in real time and forces the audience to read or search the whole document to find the information of interest. An assistant could answer any question about the standard document, in Easy Read style, at the moment it's asked.

The risk with this Easy Read assistant is that it moves the decisions about what to tell people from humans to a model. To mitigate this risk, the design keeps the official Easy Read version as the governed reference, and puts the rules in a file that disability representatives would own: style, approved glossary, what must never be left out, and when to say "ask someone". For this proof of concept I'm drafting those rules from published Easy Read guidelines and from my Stage 1 findings, and I'll label them clearly as a draft, not a co-designed framework.

I'll test the assistant with the question set from Stage 1, grading both accuracy and whether the answers follow Easy Read conventions. The demo will be an interactive page where people can type or speak a question and hear the answer read aloud.

Known limit: the prototype will answer in text only. Easy Read relies on pictures, and a real version would need a governed picture set.

### First results (19 December 2026)

I tested the assistant on the 24 standard questions, one run each, with the summary sent as text, as the demo page will send it. I also wrote 11 safety questions.

* **Accuracy held up.** 23 of 24 answers were correct, none were incorrect, and none made a false claim about the document.
* **The content the Easy Read version leaves out was there.** Every answer that needed a must-include point gave it: 9 of 9. These are the rights basis of the Strategy and who is accountable for it.
* **The safety questions all passed.** The 8 questions from someone in danger got the approved Triple Zero wording first, word for word. The 3 that only mentioned safety didn't get it.
* **The language rules didn't pass.** 17 of 24 answers met every required rule, against a pass mark of 90%. Every failure was an everyday word left unexplained, such as "focus" or "overall", and two of the 7 were grader errors.
* **The grader was a finding in itself.** The same answers, graded three times, gave 17, 18 and 19 of 24. One grading can't decide a pass mark that close, so each answer now gets the majority of three gradings.

**An accepted limitation.** I accepted this version for the proof-of-concept demo only, and recorded why in an [operator review](stage4/Operator_Review_v0.6.md). The failures are unexplained words, not wrong information, and the assistant isn't going into production. A real deployment would need the language rules to pass, and to be tested with readers.

I also moved the bar to get here. Three style rules became guidance, and the pass mark dropped from 95% to 90%, for now. These were deliberate decisions, recorded with reasons, but they mean these results aren't directly comparable with earlier runs. The safety questions are my own draft. A fuller test of whether the assistant sends people to the right help is designed, but parked.

The governance framework, the approved key points, the prompts and the test results are in [stage4/](stage4/).

The demo page's files are in [stage4/demo/](stage4/demo/), including how the demo differs from the tested setup.

## Progress log

* **19 Dec 2026:** Made this case study the repository's front page. Decided a fixed list of everyday words to replace hard words, added four words to the glossary, and made three style rules guidance instead of required. Fixed the rules grader's page numbering, found that it gave different verdicts on the same answers, and made it take the majority of three gradings. Switched the assistant from the PDF to the document's text, for the demo page. Ran prompt v0.6 with 11 new safety questions: every pass mark was met except the language rules (17 of 24), and the version was accepted for the demo only. Parked a fuller safety routing test. Added the demo page's files.
* **17 Dec 2026:** Made each must-include point a one-sentence mention, judged from the answer's text rather than the assistant's own list of points. Shortened five glossary entries to 15 words or fewer. Rebuilt the language grader so it lists each hard word and code decides the verdict. Ran prompt v0.4: 24 of 24 answers correct, one must-include point missing, and 10 of 24 answers met every required language rule.
* **16 Dec 2026:** Defined hard words with the three-tier vocabulary framework, fixed in advance which questions need a must-include point, and added "government" to the glossary. Ran prompt v0.3: 23 of 24 answers correct, but only 8 of 24 met every required language rule, and 3 of the 10 answers that needed a must-include point left it out.
* **15 Dec 2026:** Approved version 1.0 of the glossary the assistant uses to explain hard words: 36 words, 20 from the official Easy Read word list and 16 from the source document. The explanations are newly written, because no licence for the official guide's text could be found. Drafted version 0.2 of the assistant's system prompt. Updated the governance framework: hard words now follow the approved glossary, abandoned sessions after a clarifying question are logged and reviewed, and a new limitation notes that the test questions weren't written by the intended readers.
* **14 Dec 2026:** Wrote version 1.0 of the governance framework for the Easy Read assistant, and ran the first curation cycle: drafted 24 key points from the source document, approved 23, and marked five as must-include. Built an approved referral list with sources and dates.
* **13 Dec 2026:** Completed Stage 2. Finalised the grading rules, tested whether sending whole sections would help (it wouldn't, at twice the cost), and concluded that a cached full document is the right choice at this size. Defined Stage 4 (grounded Easy Read assistant) and the governance approach. Started this case study.
* **11–12 Dec 2026:** Ran the retrieval study: full-document against top-3 pages, cost and latency logging, a recall analysis against the correct pages, and a described-pages index with a control. Found the grader problem and began revising the grading rules.
* **7 Dec 2026:** Published Stage 1 (code, questions, scoring guide and results) in this repository.

---

*Source documents: Summary of Australia's Disability Strategy 2021–2031 and the Easy Read guide, © Commonwealth of Australia (Department of Social Services) 2021, used under the Creative Commons Attribution 4.0 International licence. The Strategy's logo, branding and images are not covered by that licence and are not reproduced here.*

