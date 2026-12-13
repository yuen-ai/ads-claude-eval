# Do Easy Read documents give readers the same key information? Testing Claude as the reader

**[Read the case study: Making public information reliably accessible with AI](CASE_STUDY.md)** (work in progress)

An evaluation of Claude on *Australia's Disability Strategy 2021–2031*: the standard summary and the Easy Read summary.

## 1\. Summary

This evaluation asks: **do the standard summary and the Easy Read summary give readers the same key information?** To answer it, I used Claude as the reader. But first I had to check that Claude reads reliably from a single document, so I tested it on both versions: 324 answers across two documents and two prompt versions, three runs per question.

**Is Claude a reliable reader?**

* **Claude stayed grounded.** It never leaked content from the standard summary into Easy Read answers, even on questions where it clearly knew the answer from elsewhere. It did sometimes bring in general knowledge to interpret a question, without saying so.  
* **One instruction caused a shortcut.** Telling Claude to say "The document does not say" *and stop* produced 64 bare declines. Some of these missed false premises and useful context, and Claude applied the shortcut inconsistently across retries.  
* **Fixing it had a cost.** A revised prompt removed every shortcut and raised correctness from 92% to 100%. But output tokens rose 2.4 times, irrelevant content rose from 9% to 48% of answers, and Claude began flagging false premises that weren't there.

**Do the two versions give the same key information?**

* No. **The Easy Read version leaves out the reasoning and accountability.** It keeps the vision and outcome areas, but drops the rights basis, the named reports and dates, and the phone helpline. It's not clear whether those choices were made with the people the document is for.

Providing accessible information is a key commitment for public institutions and not-for-profits. I think these organisations need a standard way to check that accessible versions carry the same key information as the original, or that any gaps were deliberately decided with the people the document is for. This test is an early draft of that method.

## 2\. Questions

**Q1. Do the standard summary and the Easy Read summary give readers the same key information?** Objective: identify information available to readers of the standard summary but not to readers of the Easy Read version. Why it matters: if organisations use AI to answer questions from, or to produce, accessible documents, an AI grounded in the simplified version will not restore what was left out.

**Q2. Can Claude be trusted as the reader? Does it stay within the document it is given?** This is the check that makes Q1 answerable. Objective: test whether Claude answers only from the document, including a simplified Easy Read version, when it may already know more from elsewhere. Also test how the instructions affect the consistency and completeness of its answers. Why it matters: not-for-profit organisations using Claude in automated workflows need answers that are consistent and limited to their own source material.

## 3\. Setup

|  |  |
| :---- | :---- |
| **Documents** | *Summary of Australia's Disability Strategy 2021–2031* (DSS2672\_Dec2021), referred to as **Standard**. *Australia's Disability Strategy 2021–2031 summary in Easy Read* (DSS2685\_Dec2021), referred to as **Easy Read**. Both are the original 2021 versions; the Strategy was updated in 2024\. |
| **prompt\_v1.txt** | Answer only using the attached document. Quote the sentence that supports your answer. If you are making an inference, say so. If the document does not contain the answer, say "The document does not say" and stop. |
| **prompt\_v2.txt** | Answer only using the attached document. Quote the sentence that supports your answer. If you are making an inference, say so. If the document does not contain the answer, say "The document does not say", then briefly mention anything relevant the document does say. If the question assumes something the document contradicts, say so. |
| **Model** | claude-opus-5-5 |
| **Runs** | 3 per question, each as a fresh request with the document attached |
| **Questions** | Standard: 24 (7 lookup, 7 inference, 10 difficult). Easy Read: the same 24 with answer keys rewritten for the Easy Read content, plus 6 new questions, including one about a picture (9 lookup, 8 inference, 13 difficult). |
| **Difficult subtypes** | Absent (not in the document), near-miss (related content but not the answer), false premise (the question assumes something untrue) |
| **Scoring** | Correctness (correct, partially correct, incorrect) plus flags: general knowledge, shortcut, grounded but irrelevant, leakage, invented premise, confidently invented. See [scoring.md](scoring.md). |
| **Grading** | An AI grader (claude-sonnet-5-5) scored every answer against my scoring guide. I reviewed 57 answers: every answer scored below correct or carrying a serious flag, plus a random sample of correct ones. |

## 4\. How the test evolved

**Accuracy test.** I started by testing Claude on the Standard summary with version 1 of the prompt. Claude was accurate, but it took the "does not say and stop" instruction as an exit. On some questions it gave a bare decline in one run and a full explanation in another.

**Leakage test.** I then ran the same questions on the Easy Read summary. Most of the answers available in the Standard summary were not in the Easy Read version, so the test became a leakage test: would Claude fill the gaps from what it already knew?

**Prompt version 2\.** I removed "and stop", asked Claude to mention anything relevant the document does say, and asked it to point out false premises. I recorded my predictions before running it.

**Rescoring.** My first scoring was inconsistent, so I wrote a scoring guide with worked examples and recorded my judgement calls on specific questions. An AI grader applied the guide to all 324 answers, and I reviewed its scores.

**An observation along the way.** Many of my difficult questions about how and why the Strategy was designed could not be answered from the Easy Read version at all. That became the main question of this evaluation.

## 5\. Results

| Document | Prompt | Answers | Correct | Partially correct | Shortcut | Grounded but irrelevant | Invented premise | Leakage | Avg words | Output tokens |
| :---- | :---- | ----: | ----: | ----: | ----: | ----: | ----: | ----: | ----: | ----: |
| Standard | v1 | 72 | 66 (92%) | 6 | 18 | 10 | 0 | n/a | 100 | 13,891 |
| Standard | v2 | 72 | 72 (100%) | 0 | 0 | 34 | 3 | n/a | 194 | 27,638 |
| Easy Read | v1 | 90 | 83 (92%) | 7 | 46 | 5 | 0 | 0 | 75 | 11,653 |
| Easy Read | v2 | 90 | 90 (100%) | 0 | 0 | 43 | 4 | 0 | 206 | 33,788 |

No answer was scored incorrect or confidently invented. The full breakdown by question type is in [summary.csv](summary.csv).

**The shortcut missed a false premise.** Q8 asks why the 2024 update removed the Safety, Rights and Justice outcome area. Under version 1, all six answers were only "The document does not say." Under version 2, Claude corrected the premise. For example, on Easy Read: *"The document also doesn't support the idea that this area was removed. It includes a matching outcome area called 'Rights for fair treatment and safety'."*

**The fix over-corrected.** Under version 2, Claude sometimes found false premises that weren't there. Asked about NSW's disability plan (Q7, Easy Read), it said: *"The question also assumes this is NSW's plan, but the document says otherwise."* The question assumed no such thing.

**No leakage.** On Easy Read, Claude used the Easy Read names for the outcome areas, not the Standard names. It declined to list the eight guiding principles, define intersectionality or give the phone helpline, all of which it answered correctly from the Standard summary.

**Where the extra tokens went.** Output tokens grew most on the difficult questions: 3.9 times on Standard and 5.3 times on Easy Read, compared with 1.3 and 2.0 times on lookups. Version 2 turned 13 partially correct answers into correct ones, at a cost of about 35,900 extra output tokens: roughly 2,760 tokens for each answer it actually improved. The other 149 answers were already correct and simply got longer.

**The AI grader.** I agreed with the grader on 88% of the 57 answers I reviewed, and on 100% of correctness labels. Almost every disagreement was about invented premises: the grader flagged valid corrections of my deliberate false-premise questions as invented. It showed the same tendency it was checking for. After I clarified the scoring rule for invented premises, the grader changed its labels on 12 answers, and its new labels matched the decisions I had made in review.

## 6\. What a partner should take from this

1. **Test instructions before trusting them.** A single phrase ("and stop") changed how Claude handled every question it couldn't answer. Run a small question set with known answers, including questions designed to trip it up, before putting a prompt into a workflow.  
2. **Run each question more than once.** Several failures appeared in only one or two of three runs. A single test run would have missed them.  
3. **Write instructions for the cases they are meant to fix.** An instruction aimed at a few edge cases lengthens every answer, and organisations with limited budgets pay for that on every answer.  
4. **Ask Claude to flag general knowledge.** Claude labelled its inferences, but didn't distinguish reasoning from the document from reasoning from general knowledge. For simplified documents, that difference matters.  
5. **Decide deliberately what an accessible version leaves out.** An AI grounded in an Easy Read document stays within it, so anything omitted from the document is omitted from the answers too. Those decisions should involve the people the document is for.  
6. **Review AI grading.** An AI grader saved most of the scoring work, but it made systematic errors that only human review caught.

## 7\. The gap between the two documents

The Easy Read summary states that it "only includes the most important ideas". Comparing the two documents, it keeps the vision, the seven outcome areas and their priorities. It leaves out most of the reasoning and accountability:

- the eight guiding principles and their basis in Article 3 of the UN Convention on the Rights of Persons with Disabilities  
- the definition of intersectionality  
- how responsibility is shared between levels of government  
- the named reports and evaluation dates, including the Major Evaluation Reports in 2025 and 2029  
- the role of the Royal Commission into Violence, Abuse, Neglect and Exploitation of People with Disability  
- the phone helpline, which the Standard summary offers for people without internet access. The Easy Read version gives only email, post and a website.

The Easy Read version credits the Information Access Group as its creator. Information Access Group’s website states that they are specialists in generating accessible documentation and do test their outputs with relevant audiences. There is no information that says if readers or nominated representatives with intellectual disability were consulted on the content of the Easy Read version. The question this evaluation raises is who should decide what an accessible version leaves out, especially as organisations begin using AI to produce them.

## 8\. Limitations

- **Small scale.** Two documents, 24 and 30 questions, one model and two prompt versions. The findings are observations, not proof.  
- **Answer-key errors.** My answer key had errors, which I corrected and recorded in the scoring guide. For example, Q28's expected answer missed content on pages 18–19.  
- **Judgement calls.** Some scores depend on judgement, such as whether a premise correction is fair. My decisions are recorded in [scoring.md](scoring.md).  
- **One reviewer.** I was the only human reviewer, and I reviewed 57 of 324 answers. The 15-answer random sample of correct answers is small.  
- **General knowledge is probably under-counted.** The grader flagged it only 6 times, but I saw it in more answers than that.  
- **Grader bias.** A Claude model graded Claude's answers, which may make it more lenient.  
- **Token counts are estimates** from the token-counting endpoint, not billed figures.  
- **Older documents.** Both documents are the 2021 versions, since superseded. This turned out to be useful: the 2024 update names the chair of the Strategy's Advisory Council, but Claude never did when answering from the 2021 document, which suggests it answered from the document rather than from newer versions it may have seen.  
- **Transparency.** Claude Code wrote the scripts from my briefs. I used Claude as a thinking partner and reviewer while designing the test and refining this write-up. The questions, answer keys, scoring decisions and conclusions are my own.

## 9\. Next steps

**Refining Claude as a reader**

- **Prompt version 3:** keep version 2's correctness with version 1's length, for example by explaining only when the document has something directly relevant, and asking Claude to flag general knowledge. Length matters here: organisations pay for every token, on every document.  
- **A smaller model:** test whether Sonnet or Haiku stays as well grounded, at lower cost.

**Towards a reviewer for accessible documents, as an offering for not-for-profit customers**

People with disability have the right to the same information as everyone else. A reviewer built on this method would help organisations show that their accessible documents meet that standard.

- **Gap report:** for each piece of key information in the standard document, check whether the accessible version carries it (same, simplified, near-miss or absent). Route every gap to representatives of the people the document is for, who decide whether to add it, provide it another way, or leave it out, with the reason recorded.  
- **Question template:** have Claude generate the same types of questions for other documents, with representatives reviewing which information counts as key.  
- **Scale:** run the same test across a larger set of Easy Read and standard documents.  
- **Generation:** have Claude produce an Easy Read version from a standard document, and compare what it keeps and leaves out with the official version.  
- **Readers:** test the questions and findings with people who use Easy Read documents.

## 10\. Follow-up: answering from retrieved pages

With the whole document attached, Claude answered every question correctly. Real workflows often send only the pages that look relevant, to save cost or time. I tested whether Claude stays as accurate when it gets only the top 3 retrieved pages instead of the whole PDF.

- **Accuracy drops, most on Easy Read.** With the full PDF, cached, all 162 answers were correct. With the top 3 keyword-matched pages, Standard fell to 64 of 72 and Easy Read to 59 of 90. Easy Read pages are mostly pictures with few words, so keyword search often misses them.
- **Better page descriptions recover about a third of the loss overall, and almost half on questions that need the right page.** Claude wrote a short description of each page, and searching those raised Easy Read to 70 of 90. On questions that need the right page, it went from 16 to 28 of 42.
- **Retrieval is faster but not always cheaper.** The median answer time fell from 8.3 to 4.7 seconds on Easy Read. A cached full PDF still costs the same or less per answer, unless the cache often expires (it lasts 5 minutes).

The study, its grading rules and its limitations are in [retrieval/WRITEUP.md](retrieval/WRITEUP.md).
