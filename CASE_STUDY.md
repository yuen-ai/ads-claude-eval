# Making public information reliably accessible with AI

**Status: work in progress.** This is a live case study. I update this document as each stage is completed, and the progress log at the end records what changed and when.

*Last updated: 13 December 2026*

---

## Why I'm doing this

Critical public documents are often written in language that many people find hard to follow. Many Australians, including people with intellectual disability, people with low literacy and people who speak English as an additional language, rely on accessible versions such as Easy Read to understand plans and policies that directly affect their lives. But an accessible version is a static, shortened copy of the original, and someone has to decide what gets left out. At the same time, more people now get their answers by asking an AI assistant instead of reading the document. That raises a question I wanted to answer with evidence rather than opinion: **can an AI assistant answer questions about a public document reliably enough to be trusted by the people who most need accessible information?**

I'm using Australia's Disability Strategy 2021–2031 as my test case, because it exists in both a standard summary and an official Easy Read version. That lets me compare how Claude handles the same content written two ways.

## The project at a glance

|Stage|Question it answers|Status|
|-|-|-|
|1. Reliability evaluation|How accurately does Claude answer from the standard and Easy Read versions?|Done (published 7 Dec 2026)|
|2. Retrieval study|What happens to accuracy, cost and speed when Claude reads only part of a document?|In progress|
|3. Accessible-document reviewer|Can AI flag what an accessible version leaves out, so a person decides?|Concept|
|4. Grounded Easy Read assistant|Can Claude answer in Easy Read style, under rules set by disability representatives?|Planned|

Each stage came out of a question the previous one raised.

## Stage 1: How reliable are Claude's responses with the full document?

I wrote 24 questions for the standard summary and 30 for the Easy Read version. They range from simple lookups to harder questions, including ones whose answer isn't in the document at all and ones built on a false assumption. I ran each question several times through the Claude API, and graded the answers with an AI grader against a scoring guide I wrote.

What I found:

* **Prompt wording changed behaviour in ways I didn't expect.** My first prompt led Claude to give bare "not in the document" replies to questions it should have engaged with. Fixing that tripled answer length and made Claude over-detect false assumptions.
* **The grader needed checking too.** I reviewed 57 graded answers by hand and agreed with the grader 88% of the time. The grader showed the same bias it was meant to catch.
* **No leakage.** Claude's Easy Read answers didn't bring in information that only appears in the standard version.
* **The Easy Read version leaves out important content.** Compared with the standard summary, it omits the rights basis of the Strategy and much of the accountability detail. The Easy Read format isn't the problem; the question is who decided to leave those parts out.

That last finding shaped everything after it.

## Stage 2: What happens when Claude only reads part of the document?

Sending a whole PDF document with every question costs money and time. The common alternative is retrieval: search the document, send only the most relevant pages, and answer from those. I tested the impact of retrieval on the reliability of Claude's responses.

I compared sending the full document, with and without prompt caching, against sending only the three highest-ranked pages, chosen by a keyword search (BM25).

What I've found so far:

* **For documents this size, sending the whole document wins.** With caching, the full document scored 100% on both versions and cost about the same per answer as retrieval, or less. Caching cut the full-document cost by about 90%. Retrieval was faster (about 4.5 seconds against 5.4 to 8.3), but that was its only advantage.
* **Retrieval hurt Easy Read far more than the standard version.** On the standard summary, retrieval scored between 88% and 96% correct, depending on the grading rules. On Easy Read, it fell to between 54% and 74%. Easy Read spreads each idea across several pages, with a few short sentences and a picture on each. A keyword search has little text to match, and three pages often can't hold a whole answer.
* **The most serious failure is a confident wrong answer.** When the right page wasn't retrieved, Claude sometimes said the document doesn't mention something it does mention. For an Easy Read reader, who is least able to check, that is worse than "I don't know".
* **Better indexing helps.** I had Claude write a short description of every page, including which section it belongs to, and searched those descriptions instead of the raw text. On Easy Read, the right page was found for 13 of 14 questions, up from 11. A control comparison confirmed the gain came from the descriptions themselves.
* **Grading partial answers is hard.** My original grader penalised Claude for accurately saying "the pages I was given don't include this", because the grader could see the whole document. I've rewritten the grading rules for retrieval and added code checks, and the regrading is under way. The fact that the score moves by 20 points depending on these rules is itself a finding.

Next in this stage: finish the regrade, test the improved retrieval end to end, and test a prompt change that makes Claude talk about "the pages I was given" instead of "the document".

## Stage 3: A reviewer for accessible documents (concept)

If an accessible version will always leave things out, the omissions should be deliberate. I'm designing a reviewer that compares an accessible version against its source and lists what's missing, so that representatives of the intended readers decide what is left out, instead of it happening by accident.

## Stage 4: A grounded Easy Read assistant (planned)

Accessible documents assume the target audience will read these documents on their own. However, this one-way experience doesn't allow for follow-up questions in real time and forces the audience to read or search the whole document to find the information of interest. An assistant could answer any question about the standard document, in Easy Read style, at the moment it's asked.

The risk with this Easy Read assistant is that it moves the decisions about what to tell people from humans to a model. To mitigate this risk, the design keeps the official Easy Read version as the governed reference, and puts the rules in a file that disability representatives would own: style, approved glossary, what must never be left out, and when to say "ask someone". For this proof of concept I'm drafting those rules from published Easy Read guidelines and from my Stage 1 findings, and I'll label them clearly as a draft, not a co-designed framework.

I'll test the assistant with the question set from Stage 1, grading both accuracy and whether the answers follow Easy Read conventions. The demo will be an interactive page where people can type or speak a question and hear the answer read aloud.

Known limit: the prototype will answer in text only. Easy Read relies on pictures, and a real version would need a governed picture set.

## How I'm building it

I design the evaluations, write the questions and scoring rules, review the results and make the judgement calls. Claude Code writes most of the code under my direction, and I review each change before it's applied. That's the working pattern I'd expect organisations to adopt: people own the decisions and the checking, and AI does the build work.

## Progress log

* **13 Dec 2026:** Defined Stage 4 (grounded Easy Read assistant) and the governance approach. Started this case study.
* **11–12 Dec 2026:** Ran the retrieval study: full-document against top-3 pages, cost and latency logging, a recall analysis against the correct pages, and a described-pages index with a control. Found the grader problem and began revising the grading rules.
* **7 Dec 2026:** Published Stage 1 (code, questions, scoring guide and results) in this repository.

---

*Source documents: Summary of Australia's Disability Strategy 2021–2031 and the Easy Read guide, © Commonwealth of Australia (Department of Social Services) 2021, used under the Creative Commons Attribution 4.0 International licence. The Strategy's logo, branding and images are not covered by that licence and are not reproduced here.*

