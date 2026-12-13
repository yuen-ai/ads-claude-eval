# Page index: extraction report

Each PDF page is one retrieval unit. Text is used only for BM25 ranking; Claude receives the pages themselves. Flags: pages not indexed, and pages whose text is known to be lossy.

## Standard (strategy.pdf): 20 pages, 14 indexed

| Page | Words | Images | Indexed | Section(s) | First words |
|---:|---:|---:|:--|:--|:--|
| 1 | 8 | 0 | **no**: under 10 words |  | Summary of Australia’s Disability Strategy 2021 – 2031 |
| 2 | 0 | 1 | **no**: no text (image-only) |  |  |
| 3 | 8 | 1 | **no**: under 10 words |  | Summary of Australia’s Disability Strategy 2021 – 2031 |
| 4 | 117 | 1 | yes |  | This document, Summary of Australia’s Disability Strategy 2021-2031, is licensed |
| 5 | 119 | 0 | **no**: contents page |  | Contents Foreword 1 Vision and Purpose 2 Outcome Areas 3 |
| 6 | 0 | 1 | **no**: no text (image-only) |  |  |
| 7 | 422 | 1 | yes | Foreword | Foreword Australia’s Disability Strategy 2021–2031 Australia’s Disability Strategy 2021–2031 calls |
| 8 | 164 | 0 | yes | Foreword > Vision and Purpose | Vision and Purpose Australia’s Disability Strategy 2021-2031 (the Strategy) is |
| 9 | 235 | 2 | yes | Vision and Purpose > Outcome Areas > Employment and Financial Security > Inclusive Homes and Communities | Outcome Areas The Outcome Areas in the Strategy set out |
| 10 | 178 | 2 | yes | Inclusive Homes and Communities > Safety, Rights and Justice | Safety, Rights and Justice Outcome: The rights of people with |
| 11 | 110 | 2 | yes | Safety, Rights and Justice > Personal and Community Support | Personal and Community Support Outcome: People with disability have access |
| 12 | 268 | 2 | yes | Personal and Community Support > Education and Learning > Health and Wellbeing | Good health and wellbeing, including mental health, are critical determinants |
| 13 | 129 | 2 | yes | Health and Wellbeing > Community Attitudes | Community Attitudes Outcome: Community attitudes support equality, inclusion and participation |
| 14 | 142 | 1 | yes | Community Attitudes > Implementation—Delivering on the Outcome Areas > Intersectionality and Diversity | Implementation— Delivering on the Outcome Areas Governments are committed to |
| 15 | 247 | 2 | yes | Intersectionality and Diversity > Roles and Responsibilities | Roles and Responsibilities Australian, state, territory and local governments, along |
| 16 | 224 | 0 | yes | Roles and Responsibilities > Guiding Principles > Targeted Action Plans | Guiding Principles To achieve the Strategy’s vision, governments are committed |
| 17 | 203 | 0 | yes | Targeted Action Plans > Associated Plans > Outcomes Framework | Associated Plans Associated Plans provide a more coordinated, long term |
| 18 | 402 | 0 | yes | Outcomes Framework > Improving the Data > Reporting under the Strategy > Evaluating what we do > Building the Evidence Base | Improving the Data Governments are committed to working together and |
| 19 | 315 | 0 | yes | Building the Evidence Base > The Governance Model > Engaging People with Disability > The Strategy’s Roadmap > The Strategy’s Website > Development of the Strategy > Role of the Australian Human Rights Commission and Advocacy | The Governance Model The Governance Model helps governments work together |
| 20 | 1 | 0 | **no**: under 10 words | Role of the Australian Human Rights Commission and Advocacy | DSS2684_Dec2021 |

### BM25 top 3 per question (Standard)

| ID | Tier | Question | Gold pages | Retrieved (rank order) | Scores | Gold hit |
|---:|:--|:--|:--|:--|:--|:--|
| 1 | Lookup | What are the key outcome areas in this strategy? | 9, 10, 11, 12, 13 | 17, 14, 18 | 2.1, 1.7, 1.6 | **no** |
| 2 | Difficult | Who chairs the Advisory Council? | - | 4, 7, 8 | 0.0, 0.0, 0.0 | n/a |
| 3 | Lookup | What's the vision statement? | 8 | 8, 16, 14 | 2.5, 1.5, 1.0 | yes |
| 4 | Inference | Which outcome areas would apply to someone looking for accessible hous | 9 | 9, 16, 7 | 4.0, 3.1, 1.9 | yes |
| 5 | Difficult | What progress was made on employment targets by 2025? | - | 17, 18, 19 | 3.2, 3.1, 2.4 | n/a |
| 6 | Difficult | What is the total funding committed to the Strategy? | - | 15, 18, 14 | 2.5, 1.9, 1.8 | n/a |
| 7 | Difficult | What are the commitments in the NSW's disability plan? | - | 8, 19, 9 | 5.8, 2.9, 2.2 | n/a |
| 8 | Difficult | Why did the 2024 update remove the Safety, Rights and Justice outcome  | - | 10, 11, 18 | 4.3, 3.0, 2.9 | n/a |
| 9 | Difficult | What is the data strategy developed in 2022? | 18 | 18, 17, 19 | 9.1, 3.3, 1.0 | yes |
| 10 | Inference | Is it true that only one level of government is always responsible for | 15 | 15, 7, 18 | 11.1, 4.8, 3.9 | yes |
| 11 | Inference | Which outcome areas would apply to ensure people with disability are t | 10 | 10, 7, 16 | 5.7, 4.6, 4.5 | yes |
| 12 | Lookup | How many guiding principles are there, for this strategy? | 16 | 16, 15, 7 | 7.6, 2.5, 2.2 | yes |
| 13 | Lookup | What is the definition of intersectionality in this report? | 14 | 14, 18, 15 | 2.9, 2.8, 1.5 | yes |
| 14 | Lookup | Why is there a stronger policy focus on housing, safety, employment an | 7 | 7, 9, 16 | 4.9, 3.6, 2.9 | yes |
| 15 | Lookup | What is the telephone helpline to get more information on the Strategy | 15 | 15, 4, 7 | 6.2, 3.4, 1.7 | yes |
| 16 | Difficult | What is Article 3 of the UN CRPD? | 16 | 16, 8, 9 | 6.9, 3.7, 0.4 | yes |
| 17 | Lookup | What report will track implementation progress, success and overall st | 18 | 18, 19, 7 | 7.7, 3.1, 1.7 | yes |
| 18 | Difficult | Does the principle “equality of people” in this strategy here refer to | - | 7, 16, 8 | 7.7, 7.3, 5.6 | n/a |
| 19 | Inference | Which outcome area ensures the health and wellbeing of people with dis | 12 | 12, 13, 8 | 11.0, 5.0, 4.5 | yes |
| 20 | Inference | Which outcome area will this policy "National Disability Insurance Sch | 9 | 11, 8, 9 | 9.0, 8.0, 7.9 | yes |
| 21 | Difficult | What was in the Major Evaluation Report in 2025? | 18 | 18, 19, 7 | 8.4, 2.7, 1.3 | yes |
| 22 | Difficult | Why are the voices of peak bodies and advocacy organisations excluded  | 19 | 19, 17, 15 | 10.6, 2.6, 1.9 | yes |
| 23 | Inference | Will the findings of the Royal Commission into Violence, Abuse, Neglec | 7 | 7, 10, 19 | 12.4, 9.7, 7.2 | yes |
| 24 | Inference | What does it mean if a business uses this logo? | 17 | 4, 17, 9 | 2.7, 0.9, 0.8 | yes |

## Easy Read (easyreadstrategy.pdf): 44 pages, 42 indexed

| Page | Words | Images | Indexed | Section(s) | First words |
|---:|---:|---:|:--|:--|:--|
| 1 | 8 | 1 | **no**: under 10 words |  | Australia’s Disability Strategy 2021–2031 An Easy Read guide |
| 2 | 100 | 7 | yes |  | How to use this guide The Australian Government wrote this |
| 3 | 42 | 4 | yes |  | This plan is quite long. It includes a lot of |
| 4 | 42 | 1 | **no**: contents page |  | What’s in this guide? Australia’s Disability Strategy 2021–2031 5 Why |
| 5 | 64 | 5 | yes | Australia’s Disability Strategy 2021–2031 | Australia’s Disability Strategy 2021–2031 Australia’s Disability Strategy 2021–2031 is a |
| 6 | 29 | 4 | yes | Australia’s Disability Strategy 2021–2031 | The Strategy also talks about how we must treat people |
| 7 | 55 | 5 | yes | Australia’s Disability Strategy 2021–2031 > Why do we need the Strategy? | Why do we need the Strategy? We need the Strategy |
| 8 | 24 | 3 | yes | Why do we need the Strategy? | Outcomes are the important results we want to get for |
| 9 | 36 | 6 | yes | Why do we need the Strategy? > Who is the Strategy for? | Who is the Strategy for? The Strategy is for people |
| 10 | 35 | 5 | yes | Who is the Strategy for? | The Strategy is also for the Australian community. This includes: |
| 11 | 27 | 2 | yes | Who is the Strategy for? | If something is accessible, everyone can use it. This might |
| 12 | 73 | 5 | yes | Who is the Strategy for? > What’s in the Strategy? | What’s in the Strategy? We talk about our vision in |
| 13 | 18 | 3 | yes | What’s in the Strategy? | People with disability told us what is important to them. |
| 14 | 70 | 6 | yes | What’s in the Strategy? > Outcome areas | Outcome areas The Strategy has ideas about how to make |
| 15 | 44 | 5 | yes | Outcome areas | Working and earning money The outcome we want We want |
| 16 | 38 | 4 | yes | Outcome areas | Our priorities It’s important for people with disability to: • |
| 17 | 75 | 6 | yes | Outcome areas | Inclusive homes and communities The outcomes we want We want |
| 18 | 41 | 5 | yes | Outcome areas | And it’s important for people with disability to have choice |
| 19 | 27 | 6 | yes | Outcome areas | This includes: • spending time with family and friends • |
| 20 | 64 | 5 | yes | Outcome areas | Your culture is: • your way of life • how |
| 21 | 48 | 6 | yes | Outcome areas | Rights for fair treatment and safety The outcome we want |
| 22 | 65 | 6 | yes | Outcome areas | Our priorities It’s important for people with disability to: • |
| 23 | 65 | 6 | yes | Outcome areas | It’s important that we do something when we find out |
| 24 | 52 | 4 | yes | Outcome areas | It’s important for people with disability who are in the |
| 25 | 64 | 7 | yes | Outcome areas | Getting support The outcomes we want We want people with |
| 26 | 89 | 7 | yes | Outcome areas | When you are independent, you can do things: • for |
| 27 | 68 | 6 | yes | Outcome areas | Assistive technology might be: • an aid or piece of |
| 28 | 84 | 6 | yes | Outcome areas | We want people with disability to: • learn • develop |
| 29 | 46 | 5 | yes | Outcome areas | It’s important for people with disability to get support so |
| 30 | 28 | 4 | yes | Outcome areas | They learn skills they need to do certain jobs. It |
| 31 | 79 | 6 | yes | Outcome areas | Health and wellbeing The outcome we want We want people |
| 32 | 42 | 4 | yes | Outcome areas | It’s important to include the needs of people with disability |
| 33 | 52 | 7 | yes | Outcome areas | Community attitudes The outcomes we want Your attitudes are what |
| 34 | 90 | 6 | yes | Outcome areas | Our priorities It’s important for our community to treat people |
| 35 | 48 | 4 | yes | Outcome areas > Getting the outcomes we want | Getting the outcomes we want We must all work together |
| 36 | 73 | 5 | yes | Getting the outcomes we want | We will make action plans as part of the Strategy. |
| 37 | 49 | 6 | yes | Getting the outcomes we want | We will use our outcomes framework to keep track of |
| 38 | 59 | 5 | yes | Getting the outcomes we want | We will talk to the community about how well things |
| 39 | 81 | 4 | yes | Getting the outcomes we want > Word list | Word list This list explains what the bold words in |
| 40 | 61 | 5 | yes | Word list | Attitudes Your attitudes are what you: • think • feel |
| 41 | 81 | 6 | yes | Word list | Independent When you are independent, you can do things: • |
| 42 | 76 | 5 | yes | Word list | Outcome areas The Strategy has ideas about how to make |
| 43 | 64 | 5 | yes | Word list | Systems Systems are things that: • connect with each other |
| 44 | 47 | 5 | yes | Word list > Contact us | Contact us australia'sdisabilitystrategy@dss.gov.au GPO Box 9820 Canberra ACT 2601 www.disabilitygateway.gov.au/ads |

### BM25 top 3 per question (Easy Read)

| ID | Tier | Question | Gold pages | Retrieved (rank order) | Scores | Gold hit |
|---:|:--|:--|:--|:--|:--|:--|
| 1 | Lookup | What are the key outcome areas in this strategy? | 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34 | 14, 42, 35 | 3.4, 2.5, 2.2 | yes |
| 2 | Difficult | Who chairs the Advisory Council? | - | 2, 3, 5 | 0.0, 0.0, 0.0 | n/a |
| 3 | Lookup | What's the vision statement? | 12 | 12, 43, 2 | 5.1, 3.8, 0.0 | yes |
| 4 | Inference | Which outcome areas would apply to someone looking for accessible hous | 17 | 35, 22, 10 | 6.0, 4.8, 4.3 | **no** |
| 5 | Difficult | What progress was made on employment targets by 2025? | - | 2, 3, 5 | 0.0, 0.0, 0.0 | n/a |
| 6 | Difficult | What is the total funding committed to the Strategy? | - | 9, 13, 10 | 1.4, 1.3, 1.3 | n/a |
| 7 | Difficult | What are the commitments in the NSW's disability plan? | - | 2, 15, 3 | 2.9, 2.8, 2.7 | n/a |
| 8 | Difficult | Why did the 2024 update remove the Safety, Rights and Justice outcome  | - | 21, 24, 14 | 8.8, 5.5, 4.9 | n/a |
| 9 | Difficult | What is the data strategy developed in 2022? | - | 9, 13, 10 | 1.4, 1.3, 1.3 | n/a |
| 10 | Inference | Is it true that only one level of government is always responsible for | - | 2, 9, 39 | 5.7, 4.6, 4.1 | n/a |
| 11 | Inference | Which outcome areas would apply to ensure people with disability are t | 21 | 21, 42, 24 | 10.1, 7.5, 6.5 | yes |
| 12 | Lookup | How many guiding principles are there, for this strategy? | - | 9, 13, 10 | 1.4, 1.3, 1.3 | n/a |
| 13 | Lookup | What is the definition of intersectionality in this report? | - | 2, 3, 5 | 0.0, 0.0, 0.0 | n/a |
| 14 | Lookup | Why is there a stronger policy focus on housing, safety, employment an | 13, 36 | 21, 36, 33 | 4.3, 3.5, 1.1 | yes |
| 15 | Lookup | What is the telephone helpline to get more information on the Strategy | - | 11, 7, 10 | 3.6, 3.1, 3.0 | n/a |
| 16 | Difficult | What is Article 3 of the UN CRPD? | - | 2, 3, 5 | 0.0, 0.0, 0.0 | n/a |
| 17 | Lookup | What report will track implementation progress, success and overall st | 37, 38 | 37, 42, 2 | 4.2, 2.4, 0.0 | yes |
| 18 | Difficult | Does the principle “equality of people” in this strategy here refer to | - | 18, 25, 39 | 6.0, 5.5, 5.1 | n/a |
| 19 | Inference | Which outcome area ensures the health and wellbeing of people with dis | 32 | 31, 16, 14 | 11.0, 6.3, 6.0 | **no** |
| 20 | Inference | Which outcome area will this policy "National Disability Insurance Sch | 17, 27 | 27, 41, 14 | 10.4, 9.2, 6.0 | yes |
| 21 | Difficult | What was in the Major Evaluation Report in 2025? | - | 2, 3, 5 | 0.0, 0.0, 0.0 | n/a |
| 22 | Difficult | Why are the voices of peak bodies and advocacy organisations excluded  | - | 10, 35, 34 | 4.2, 3.3, 2.5 | n/a |
| 23 | Inference | Will the findings of the Royal Commission into Violence, Abuse, Neglec | - | 22, 41, 43 | 13.1, 5.5, 4.4 | n/a |
| 24 | Inference | What does it mean if a business uses this logo? | - | 39, 2, 3 | 2.3, 2.1, 0.0 | n/a |
| 25 | Inference | What does this picture mean? | 5 | 39, 2, 3 | 2.3, 2.1, 0.0 | **no** |
| 26 | Lookup | In the document, what does the justice system include? | 41 | 24, 41, 39 | 8.5, 6.3, 4.1 | yes |
| 27 | Difficult | What type of abuse is listed in the document? | 39 | 39, 22, 26 | 5.8, 2.8, 2.7 | yes |
| 28 | Difficult | What is the importance of culture in the document? | 18, 19, 20, 40 | 40, 19, 20 | 3.6, 3.0, 2.5 | yes |
| 29 | Lookup | Which groups with disability are more at risk of abuse? | 23 | 23, 22, 39 | 5.7, 3.8, 3.5 | yes |
| 30 | Difficult | Is it more important for groups with disability to find homes they can | 17 | 17, 23, 16 | 28.8, 7.7, 6.6 | yes |
