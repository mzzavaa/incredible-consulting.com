---
title: "Old Construction Files, Searchable"
page_title: "Digitise Construction Files with AI, Names Stay Inside"
description: "Paper files and large drawings that should be found on a screen, while the names stay in the building. One test run is measured. We also say what is not."
weight: 60
draft: false
image: "img/mood/key.webp"
eyebrow: "Industry: construction"
headline_2: "The names stay inside."
---

Somebody knows that the drawing exists. It is in a box, in a folder, maybe folded, maybe
torn. Today a person goes and looks for it.

## The situation

An archive of construction files on paper should become searchable on a screen: by plot, by
case number or by keyword. The files hold letters, permits and large drawings.

## What made it hard

- **Nothing looks the same.** Every decade had other forms, other stamps and other labels. A
  fixed template has nothing to hold on to.
- **The files are full of names.** Applicants, neighbours, planners.
- **Drawings are large and damaged.** Folded, torn, faded, or carbon copies.

## What was built

{{< slide src="projects-files-boundary" alt="Diagram with two areas. In the building, files are scanned, the text is read and names are replaced by placeholders. The key that connects placeholders and real names stays in the building. Only text without names goes outside to be processed. The result comes back as a searchable file with type, date and case number. A dashed line shows that real values can be put back as an option. Measured in one run: every file passed the automatic check before release. Not checked yet: the same by a person, and on drawings." caption="What stays in the building and what leaves it. The way back for real values is designed as an option." >}}

Scanning, text recognition and the replacement of names run on a machine in the building. Only
the text with placeholders goes out. An AI model then fills in what each document is: its
type, its date and its case number.

## One run, and what it shows

| Measured or counted in the test run | |
|---|---|
| Pages scanned | more than 900, in more than 200 files |
| Time | about an hour and a half, on an ordinary workstation |
| Documents the AI found in them | between 350 and 400 |
| Documents that got a type | about 98 percent |
| Documents with type, date and case number | about 56 percent |
| Large drawings recognised as separate documents | all but one, of more than 50 |
| Files that passed the automatic check for names | all of them, with several thousand places replaced |

The figures are rounded.

Not checked yet:

- whether the documents the AI found match the paper
- whether the type is the right one
- how well the text on drawings is read
- whether a person finds names that the automatic check missed

This list matters more than the table. A document that got a type did not necessarily
get the right one.

## What was decided, and why

**Paper between the documents, not AI.** The AI found most borders between documents in a
stack, but not all of them, and nobody had verified the result. The decision was to
put a separator sheet between them before scanning. It is cheaper and more reliable.

**Not everything automatic.** One hundred percent was never the goal. Most of it should run by
itself, and there is a planned way for the rest.

**A person decides when the system is unsure.** Nothing is deleted without somebody
confirming it.

**The address is not for us to decide.** It is the most useful word to search for, and it is
personal data. The data protection officer decides if it is put back.

## What is not built yet

Two parts exist as a decision or a design: a note that says if a drawing was approved, read
from the stamp on it, and the sorting of incoming mail.

## What to settle before the next one

Linda settles five points before anything is built:

1. Which fields have to be correct, and which are a bonus?
2. Who looks at the cases where the system is unsure?
3. How many mistakes can each field tolerate?
4. Who accepts the result, and how many days do they have for it?
5. How do the reports stay free of figures about individual people?

## What research says

**Splitting a stack is a known problem.** A team that worked with a German federal archive
trained a model for it and reached "an accuracy up to 93 %"
([Wiedemann and Heyer, 2018](https://arxiv.org/abs/1710.03006)). The model was built for that
archive, and newer models may do better. It does show why a sheet of paper is a fair
competitor.

**Removing names is not the same as anonymous.** A study estimated that "99.98% of Americans
would be correctly re-identified in any dataset using 15 demographic attributes"
([Rocher and others, 2019](https://doi.org/10.1038/s41467-019-10933-3)). That was about tables
with data on people, not construction files. But an address or a case number can also lead
to a person.

**The law makes the same difference.** Under the GDPR, data that can be connected to a person
again "by the use of additional information should be considered to be information on an
identifiable natural person" ([Recital 26](https://gdpr-info.eu/recitals/no-26/)). Here the
additional information is the key, and it stays in the building. The placeholders alone do not
settle the question, so the data protection officer is part of the project.

## Technology

Text recognition and name replacement on a local machine, and an AI model that reads the text
with placeholders. The products are not public.

## The longer version

[AI in construction: what works, and what does not](https://www.lindamohamed.com/ai-in-construction),
on lindamohamed.com.

## Read next

- [Hybrid AI: which workload goes where](https://incredible-consulting.org/hybrid-ai/where-it-runs/)
- [Rules on data: GDPR, AI Act and Data Act](https://incredible-consulting.org/hybrid-ai/rules-on-data/)

## Sources

Checked on 2 January 2027. For the first two sources we read the abstract, for the third one
the full recital.

1. Wiedemann, G. and Heyer, G. (2018).
   [Page Stream Segmentation with Convolutional Neural Nets Combining Textual and Visual Features](https://arxiv.org/abs/1710.03006).
   LREC 2018.
2. Rocher, L., Hendrickx, J. M. and de Montjoye, Y.-A. (2019).
   [Estimating the success of re-identifications in incomplete datasets using generative models](https://doi.org/10.1038/s41467-019-10933-3).
   Nature Communications.
3. Regulation (EU) 2016/679, General Data Protection Regulation,
   [Recital 26](https://gdpr-info.eu/recitals/no-26/).
