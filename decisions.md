# Decision record

Name:Nafish
Roll:1527
Repository URL:https://github.com/mdNafish1527/Retrieval

## Baseline

```
questions 50   Recall@10 0.76   MRR 0.67   no-answer 0.60   stale 0.07   0.2 ms/query

slice              n   recall      MRR
bangla             6     1.00     0.83
bangla→english     6     0.00     0.00
banglish           5     0.60     0.50
course_code        5     1.00     0.77
date               5     0.40     0.27
english            8     1.00     1.00
permission         3     1.00     1.00
stale              3     1.00     1.00
table              4     1.00     0.88

recall = share of questions whose notice is in the top 10.  MRR = how near the top (1.0 = always first).
no-answer = share of no-answer questions where search returned nothing.  stale = an old, replaced notice came first.

saved to results/baseline.json

```

## D1. Tokenizer

| Option | Recall@10 | MRR | Slices that changed |
|--------|----------:|----:|---------------------|
| split (baseline) | 0.76 | 0.67 | none (reference); no-answer 0.60 |
| words | 0.77 | 0.67 | date recall +0.10, table MRR -0.06; no-answer 0.20 |
| stem | 0.77 | 0.67 | same as words; stale 0.07 to 0.04 |
| ngrams | 0.77 | 0.71 | bangla MRR +0.08, course_code MRR +0.13, date MRR +0.17, table MRR -0.07; no-answer 0.00, stale 0.13, 0.6 ms |

**I chose:** ngrams
**Because:** your own reason with one number from your table
**What it costs:** YOUR WORDS

## D2. Chunking

| Option | Recall@10 | MRR | Slices that changed |
|--------|----------:|----:|---------------------|
| whole (my D1) | 0.77 | 0.71 | reference |
| heading | 0.77 | 0.68 | banglish MRR -0.13, course_code MRR -0.15, stale MRR -0.17; stale 0.18 |
| heading + add_title | 0.79 | 0.71 | banglish recall +0.20, bangla MRR +0.08, stale MRR -0.22; stale 0.11 |

**I chose:** YOUR WORDS
**Because:** YOUR WORDS
**What it costs:** YOUR WORDS

## D3. Retriever

| Option | Recall@10 | MRR | ms / query | bangla→english recall |
|--------|----------:|----:|-----------:|----------------------:|
| bm25 | 0.79 | 0.71 | 0.9 | 0.00 |
| dense | 0.88 | 0.79 | 17.0 | 0.67 |
| hybrid | 0.77 | 0.72 | 18.4 | 0.00 |

**I chose:** YOUR WORDS
**Because:** YOUR WORDS
**What it costs:** YOUR WORDS

## D4. Old notices

| drop_superseded | Recall@10 | stale | Questions that changed (from --misses) |
|-----------------|----------:|------:|----------------------------------------|
| false | 0.88 | 0.07 | none (reference) |
| true | 0.86 | 0.00 | q031 becomes a miss (notice 088 hidden by 117) |

**I chose:** YOUR WORDS
**Because:** YOUR WORDS

## The club notice (IIT-2026-155)

your own paragraph

## My 10 new test questions

| qid | question | must find | slice | my final config finds it? |
|-----|----------|-----------|-------|---------------------------|
| s001 | which lab is the cloud cost optimisation workshop on 8 May 2025 in | IIT-2026-040 | english | yes |
| s002 | how many seats in the competitive programming workshop | IIT-2026-058 | english | yes |
| s003 | hands-on workshop on 7 July 2026 | IIT-2026-068 | date | yes |
| s004 | CSE 4103 class cancelled 8 April | IIT-2026-029 | course_code | yes |
| s005 | invigilation duty roster 3rd semester | none (faculty-only) | permission | yes |
| s006 | CSE 4116 er class bondho kobe | IIT-2026-034 | banglish | yes |
| s007 | MSSE 601 er 7 July 2025 er class ki bondho | IIT-2026-070 | banglish | yes |
| s008 | ৩ জুলাই ২০২৬ এর ডেটা প্রাইভেসি সেমিনার কোথায় | IIT-2026-095 | bangla→english | yes |
| s009 | CSE 4115 এর ক্লাস কবে বাতিল | IIT-2026-009 | bangla | yes |
| s010 | CSE 4115 midterm date | IIT-2026-117 | stale | yes |

The one(s) my final config still gets wrong, and why:



## My own test

Which test I wrote in `tests/test_examples.py`, and did it fail before the change?



## Final result

```
questions 60   Recall@10 0.88 (+0.10)   MRR 0.82 (+0.14)   no-answer 0.00 (-0.50)   stale 0.00 (-0.06)   20.9 ms/query
(compared with baseline60: the original config measured on the same 60 questions, Recall@10 0.78, MRR 0.68)

slice              n          recall             MRR
bangla             7    1.00 (+0.00)    1.00 (+0.14)
bangla→english     7    0.71 (+0.71)    0.44 (+0.44)
banglish           7    0.86 (+0.14)    0.86 (+0.44)
course_code        6    1.00 (+0.00)    1.00 (+0.19)
date               6    0.58 (+0.08)    0.45 (+0.06)
english           10    1.00 (+0.00)    1.00 (+0.00)
permission         3    1.00 (+0.00)    1.00 (+0.00)
stale              4    0.75 (-0.25)    0.75 (-0.25)
table              4    1.00 (+0.00)    0.83 (-0.04)
```

## Agent log

| What I asked the agent for | Test or number I checked first | What I checked after |
|----------------------------|--------------------------------|----------------------|
| | | |
