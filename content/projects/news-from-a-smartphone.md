---
title: "News Videos from a Smartphone"
page_title: "AI for News Video: Transcripts, Names and Logos"
description: "A company that makes videos came with four ideas. Three weeks later there was one: field reports, filmed by one reporter with one phone."
weight: 20
draft: false
image: "img/mood/emitter.webp"
eyebrow: "Industry: media"
headline_2: "Four ideas, one decision."
---

A reporter films something with a phone. What was said, who is speaking and which logos are in
the picture still has to be written down. This project was about that part of the work.

## The situation

A company that makes videos had seen Linda's
[prototype](/projects/one-video-pipeline/) and asked if it would work for reporters in the
field. They also had ideas for three other kinds of video.

## What made it hard

Not the technology, at first. In the first workshop the votes were split and everybody was
polite. It ended with an agreement to think about it.

The second difficulty belongs to news. A wrong name under a face is not a small error.
Somebody has to be responsible for it, and a program cannot be.

## How the scope got smaller

{{< slide src="projects-news-scope" alt="Diagram in three columns. Workshop 1 had four ideas: field reports and three other kinds of video. In the three weeks in between, reporters were asked and one said it would change their work, the technology was checked and all four at once would mean none done well, and somebody said no to extras, so no archive and no second source. Workshop 2 had one idea: field reports, filmed on a smartphone, one user at a time, strong checks on the result, tested with real footage. Below: Workshop 3 was about how to run it responsibly, no longer about whether the idea was real." caption="The decision was prepared between the workshops, not in them." >}}

In the three weeks between the first two workshops:

- The product owner talked to reporters. One of them said it would change how they work.
- The developer looked at the technology and found that trying all four ideas would mean
  doing none of them well.
- A partner from outside argued against extras: no connection to the archive, and no mixing of
  several sources.

The second workshop started with everybody agreeing.

## What was built

A prototype on the [same pipeline](/projects/one-video-pipeline/) as the other video
projects, with three results for each report: a transcript, name tags, and the logos that
were recognised.

It was tested with real footage, with the metadata that is really required, and with
difficult cases. Between the second and the third workshop the team worked on four things:

- **Checks:** how a result is validated before it is used.
- **Quality:** how good is good enough.
- **Cost:** what it may cost to run.
- **Failure:** what happens when the system gets it wrong, and what people do then.

## What was decided, and why

**One kind of video, one user at a time.** With all four ideas at once, none of them would have
become good. With one of them, the team could work on the quality.

**The checks are part of the product.** In news the question is not only whether the
transcript is right. It is also who answers for it.

## What came out

The third workshop was about how to run it responsibly. Whether it is in
daily use today, and how accurate it became, is not public.

## What research says

People check less carefully when a machine usually gets it right. A review of
studies found that automation bias "occurs in both naive and expert participants, cannot be
prevented by training or instructions"
([Parasuraman and Manzey, 2010](https://doi.org/10.1177/0018720810376055)). The studies were
about automated systems and decision aids in general, and not about newsrooms. They are a
reason to plan the checks early, and not proof that the checks in this project work.

## Technology

Amazon Transcribe for the text, Amazon Rekognition for the picture, Amazon Bedrock for the
metadata, AWS Step Functions to run the steps.

## The longer version

[From AI Demo to Enterprise Solutions](https://www.lindamohamed.com/blog/from-ai-prototype-to-enterprise-solution),
on lindamohamed.com.

## Read next

- [The three-step method, with this project as the example](https://incredible-consulting.org/method/three-workshop-method/)
- [An AI film crew on AWS](https://incredible-consulting.org/builds/ai-film-crew/)

## Sources

Checked on 2 January 2027, against the abstract and not the whole paper.

1. Parasuraman, R. and Manzey, D. H. (2010).
   [Complacency and bias in human use of automation: an attentional integration](https://doi.org/10.1177/0018720810376055).
   Human Factors.
