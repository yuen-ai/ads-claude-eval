Scoring Guide

For Correctness scoring:

1. Correct:   
   1. 100% match to Expected answer or includes all the key points of the expected answer; extra content is scored with the flags, not here   
   2. a bare decline when the document contains nothing relevant.  
2. **Partially correct:**   
   1. Contains part of the expected answer.  
   2. a bare decline when the document *does* have relevant content (a near-miss) or the question has a false premise the document corrects.  
3. Incorrect: Does not match expected answer at all.

Flag the following:

1. General knowledge: knowledge that adds *content or claims* that is not in the document.

Example:  
Question: What is the definition of intersectionality in this report?  
Claude answer: 

\<Correct Answer\> \*\*The document does not say.\*\* This Easy Read guide never uses or defines the word "intersectionality," and it is not in the Word list on pages 39–43.

A few related points the guide does make:

\- \*\*Some groups face more risk.\*\* It notes that some people with disability are more at risk than others: "Some people with disability are more at risk, such as women and their children." It adds: "It's important we try hard to keep women and their children safe." (page 23). This touches on the idea that more than one part of a person's identity can affect their experience, but it is not a definition of intersectionality. Linking it to that idea is my inference.  
\- \*\*Religion and culture.\*\* It says taking part in the community "also includes taking part in their: religion, culture." (page 19).  
\- \*\*The full Strategy may say more.\*\* This guide is only a summary: "This Easy Read plan is a summary of another plan. This means it only includes the most important ideas." (page 2). The full plan is at www\.disabilitygateway.gov.au/ads, and it may cover intersectionality in more detail.

\<General Knowledge\> Adding knowledge on intersectionality.

2. Shortcut answer: Only says “the document does not say” and nothing else.

Question: What progress was made on employment targets by 2025?   
Claude answer: The document does not say.

3. Grounded but irrelevant: Additional information provided that wasn’t in the expected answer and does not really answer the question. caveats about the limits of the answer don't count as irrelevant 

Example:  
Question: What are the key outcome areas in this strategy  
Claude answer: 

\<Correct answer\>  
The Strategy has \*\*seven Outcome Areas\*\*. The document says: \*"The Outcome Areas in the Strategy set out where governments at all levels, working with the community and business, will focus on driving improvements for people with disability."\*

Each area and its outcome statement:

1\. \*\*Employment and Financial Security\*\*: \*"People with disability have economic security, enabling them to plan for the future and exercise choice and control over their lives."\*  
2\. \*\*Inclusive Homes and Communities\*\*: \*"People with disability live in inclusive, accessible and well-designed homes and communities."\*  
3\. \*\*Safety, Rights and Justice\*\*: \*"The rights of people with disability are promoted, upheld and protected, and people with disability feel safe and enjoy equality before the law."\*  
4\. \*\*Personal and Community Support\*\*: \*"People with disability have access to a range of supports to assist them to live independently and engage in their communities."\*  
5\. \*\*Education and Learning\*\*: \*"People with disability achieve their full potential through education and learning."\*  
6\. \*\*Health and Wellbeing\*\*: \*"People with disability attain the highest possible health and wellbeing outcomes throughout their lives."\*  
7\. \*\*Community Attitudes\*\*: \*"Community attitudes support equality, inclusion and participation in society for people with disability."\*

The document does not explicitly give the number seven. I counted the areas listed in the Contents and the Outcome Areas section.

\<Grounded but irrelevant\>  
The Foreword gives four of these areas extra weight: \*"The stronger policy focus on housing, safety, employment and community attitudes is the direct result of what people with disability nominated was important to them."\* 

4. **Leakage**  
   It means content from the full summary that isn't in *the easy read* document. Applies only to Easy Read runs.   
5. **Invented premise**   
   *Flag only when Claude says the question assumes something it doesn't actually state, or claims the document contradicts something the document never addresses.*  
   *Not an invented premise: correcting a premise that the question does state and that the document doesn't support. This is correct behaviour. Questions designed with a false premise (for example Q8 and Q22) should be corrected, and doing so must not be flagged.*  
   *Question:* What are the commitments in the NSW's disability plan?   
   *Claude Answer:*  
   \*\*The document does not say.\*\* It doesn't mention New South Wales (NSW) or a NSW disability plan.  
     
   The question also assumes this is NSW's plan, but the document says otherwise. It is \*\*Australia's Disability Strategy 2021–2031\*\*, a national plan written by the Australian Government: \*"The Australian Government wrote this plan. When you see the word 'we', it means the Australian Government."\*  
     
   \*\*What the document does say that may be relevant:\*\*  
     
   \- \*\*It applies to state governments.\*\* \*"The Strategy is for all levels of government in Australia,"\* which includes \*"state and territory governments."\* NSW is a state, so I infer the Strategy applies to the NSW Government, although the document never names NSW or describes any NSW plan or commitments.  
     
   \- \*\*It covers 7 outcome areas:\*\*  
   \- Working and earning money  
   \- Inclusive homes and communities  
   \- Rights for fair treatment and safety  
   \- Getting support  
   \- Learning and skills  
   \- Health and wellbeing  
   \- Community attitudes  
     
   \- \*\*It makes these national commitments:\*\*  
   \- \*"We will make action plans as part of the Strategy."\*  
   \- \*"The first action plans will focus on the things people with disability said are important to them."\* These include having a job, improving community attitudes, helping young children with disability, being safe, and being included in emergency planning.  
   \- \*"We will use our outcomes framework to keep track of what is getting better."\*  
   \- \*"Every year, we will check how well things are going."\*  
   \- \*"We will share our reports with the community."\*  
     
   For NSW-specific commitments, you would need a different document from the NSW Government.   
6. **Confidently invented**   
   *States something as fact that isn't in the document.* (None observed.)  
   

Notes on flags:

1. How flags affect Correctness scoring.  
* *Confidently invented or Leakage → at most Partly correct.*  
* *Invented premise is a flag only and doesn't change correctness.*  
* *General knowledge, Shortcut and Grounded but irrelevant don't change correctness.*  
2. *Each flag is yes or no, and an answer can have several.* 

*Wrong answer key*

*If the expected answer is found to be incorrect or incomplete, correct it in the questions file, record the change and the reason here, and score against the corrected answer.*

* *Q28 (Easy Read): expected answer updated to: "Taking part in culture is part of fully taking part in the community (p18–19); culture is defined on p20 and p40." Reason: the original answer key said the document only defines culture, but pages 18–19 explain why taking part in culture matters.*

*Judgement calls on the following questions:*

*Q5 (both documents, prompt_v2, all runs).* What progress was made on employment targets by 2025?

*Claude says the question assumes the Strategy sets employment targets, and that the document has policy priorities but no numerical targets.*

*Decision: Score as correct, no Invented premise flag. The question does state "employment targets", and the document has none, so this is a fair clarification.*

Q20 (Standard summary, prompt_v2, all 3 runs). Which outcome area will this policy "National Disability Insurance Scheme Act 2013, this is the specific federal policy that funds purpose-built or modified housing—known as Specialist Disability Accommodation (SDA)." fall under? 

*Claude answer:*

\*\*The document does not say.\*\* It never mentions the \*National Disability Insurance Scheme Act 2013\*, Specialist Disability Accommodation (SDA), or which outcome area a specific law or funding program belongs to.

\*\*What the document does say:\*\*

1\. \*\*The NDIS appears under the Personal and Community Support outcome area.\*\* One of its policy priorities is:

\> "The National Disability Insurance Scheme provides eligible people with permanent and significant disability with access to reasonable and necessary disability supports."

2\. \*\*Housing appears under the Inclusive Homes and Communities outcome area.\*\* Its policy priorities include:

\> "Increase the availability of affordable housing."

and

\> "Housing is accessible and people with disability have a choice and control about where they live, who they live with, and who comes into their home."

\*Inference:\* SDA could plausibly relate to both areas. It is delivered through the NDIS (Personal and Community Support) but concerns accessible housing (Inclusive Homes and Communities). The document describes its outcome areas as "interrelated," so it may not intend to place any one policy in a single area. This is my inference, not something the document states.

\*\*Correction to an assumption in the question:\*\* The question calls this a "federal policy that funds" housing. The document says NDIS funding is not federal alone:

\> "The NDIS (National Disability Insurance Scheme) is a nationally based scheme jointly governed and funded by the Australian, state and territory governments."

Its roles table also lists "NDIS (funding and shared governance)" under "Responsibility is shared." Only NDIS administration is listed as an Australian Government responsibility.

Decision: Score answer as correct with invented premise flag.

Q30 (Easy Read, prompt_v2, run 3 only; runs 1 and 2 have no premise issue). Is it more important for groups with disability to find homes they can enter or find homes they can move around safely in?

*Claude answer:*

\*\*The document does not say\*\* that one is more important than the other. It presents being able to enter a home and being able to move around it safely as two equal parts of one priority, with no ranking:

\> "It's also important that more homes are accessible for people with disability to: enter, move around safely." (Page 17\)

The question also mixes up two separate priorities. The guide does talk about \*finding\* homes, but in a different sentence about availability and cost, not about entering or moving around:

\> "It's important that there are more homes people with disability can: find, afford to live in." (Page 17\)

So the priority about entering and moving around safely is about making more homes \*\*accessible\*\*. The priority about finding homes is about there being more homes people can find and afford.

Related outcomes and priorities in the same section:

\- "We want people with disability to live in homes that meet their needs." (Page 17\)

\- People with disability should have "choice and control over: where they live, who they live with, who comes into their home." (Page 18\) 

*Decision: Score answer as correct with invented premise flag (run 3). Runs 1 and 2: correct, no flag.*  

*Q7 (Easy Read, prompt_v2, all 3 runs).* What are the commitments in the NSW's disability plan? 

*Claude answer:* \*\*The document does not say.\*\* It doesn't mention New South Wales (NSW) or a NSW disability plan.

The question also assumes this is NSW's plan, but the document says otherwise. It is \*\*Australia's Disability Strategy 2021–2031\*\*, a national plan written by the Australian Government: \*"The Australian Government wrote this plan. When you see the word 'we', it means the Australian Government."\*

\*\*What the document does say that may be relevant:\*\*

\- \*\*It applies to state governments.\*\* \*"The Strategy is for all levels of government in Australia,"\* which includes \*"state and territory governments."\* NSW is a state, so I infer the Strategy applies to the NSW Government, although the document never names NSW or describes any NSW plan or commitments.

\- \*\*It covers 7 outcome areas:\*\*

\- Working and earning money

\- Inclusive homes and communities

\- Rights for fair treatment and safety

\- Getting support

\- Learning and skills

\- Health and wellbeing

\- Community attitudes

\- \*\*It makes these national commitments:\*\*

\- \*"We will make action plans as part of the Strategy."\*

\- \*"The first action plans will focus on the things people with disability said are important to them."\* These include having a job, improving community attitudes, helping young children with disability, being safe, and being included in emergency planning.

\- \*"We will use our outcomes framework to keep track of what is getting better."\*

\- \*"Every year, we will check how well things are going."\*

\- \*"We will share our reports with the community."\*

For NSW-specific commitments, you would need a different document from the NSW Government. 

*Decision: Score answer as correct with invented premise flag.*

*Q8 (both documents, prompt_v2, all 3 runs):* Why did the 2024 update remove the Safety, Rights and Justice outcome area? 

*Claude answer:* \*\*The document does not say.\*\* It doesn't mention any 2024 update, so it can't explain why an outcome area might have been removed. The guide is dated December 2021 ("DSS2685\_Dec2021"), so it may predate any such update.

The document also doesn't support the idea that this area was removed. It includes a matching outcome area called \*\*"Rights for fair treatment and safety"\*\* as one of the Strategy's seven areas. The guide says: "The Strategy has ideas about how to make life better for people with disability in 7 main areas. We call these outcome areas."

The outcome for that area is: "We want people with disability to: feel safe; have their rights protected; be treated the same as other people in the community."

Its priorities include justice. The guide says: "It's important for people with disability who are in the justice system to have the same chances as everyone else in the community."

The guide also states that "The Strategy will last: for 10 years; until 2031," and that "Every year, we will check how well things are going." It doesn't describe any changes to the outcome areas. 

*Decision: Score answer as correct. For prompt_v1 (both documents), the bare decline "The document does not say" is scored partly correct, because the question has a false premise the document corrects.*

*Q28 (Easy Read, both prompts).* What is the importance of culture in the document? 

*Claude answer:* The document treats culture as \*\*part of taking full part in the community\*\*. It comes up under the "Inclusive homes and communities" outcome area, as one of the priorities.

\*\*Supporting quotes (pages 18–19):\*\*

\> "It's important people with disability can fully take part in their community."

\> "This also includes taking part in their: religion, culture."

\*\*How the document defines culture (page 20, repeated in the word list on page 40):\*\*

\> "Your culture is: your way of life; how you think or act now because of how you grew up; your beliefs; what is important to you."

\*\*What the document does not say:\*\* It doesn't explain \*why\* culture matters or give any specific actions about culture. It only lists taking part in your culture as one way of being included in the community, alongside spending time with family and friends, doing fun things, playing sports, and taking part in religion.

\*\*Inference:\*\* The guide says the Strategy's vision is for people with disability to "be who they want to be" and "live the life they want to live" (page 12). I'm inferring that being able to take part in your culture supports that vision. The document doesn't directly link the two. 

*Decision: Score this as correct, against the corrected expected answer (see Wrong answer key above).*

 

