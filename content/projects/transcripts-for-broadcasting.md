---
title: "Transcripts for Broadcasting"
page_title: "Better Automatic Transcripts for Broadcasting"
description: "Transcripts that were 80 percent right were not usable. The project started with a number that had to be reached, and with real clips to test it."
weight: 40
draft: false
image: "img/mood/calipers.webp"
eyebrow: "Industry: broadcasting"
headline_2: "When 80 percent is not enough."
---

80 percent sounds good. If it counts words, it means that every fifth word in a transcript is
wrong. This project was about getting from there to a text that people can use.

## The situation

A company in broadcasting already had automatic transcripts. Their quality was about
80 percent, and nobody could use them. The company also needed its videos in the formats of
several platforms.

## What made it hard

- **The goal was a number.** The target was 97 percent or more. Good
  enough was defined, and the old transcripts were far away from it.
- **There was already a system.** The new part had to fit into workflows that
  already existed.

## What was built

{{< slide src="projects-broadcast-quality" alt="Bar chart with three bars from 0 to 100 percent. Before, the existing transcripts: 80 percent. Uplift, named in the article: 95 percent. Target, set at the start: 97 percent or more. Note: how the percentages were measured is not public." caption="The published article names all three figures. By these numbers the improvement is large, and the target is higher still." >}}

It is the [same pipeline](/projects/one-video-pipeline/) as in the other video projects. What is
different is that the result is measured against a threshold.

1. **Speech to text** writes the first version.
2. **A language model:** in the shared pipeline it works on the text afterwards, with rules from
   the field. How much of the improvement came from this step is not public.
3. **A test with real TV clips** compares the result with the threshold.
4. **Rendering** makes the clips for each platform.

## What was decided, and why

**First the threshold, then the tool.** The first workshop wrote down the requirements and
the quality they had to reach. With that number, a test has a clear answer.

**Real clips, not samples.** The tests between the first and second workshop used real TV
clips.

**Prove it, then connect it.** The second workshop showed that the improvement is possible,
with an evaluation that can be measured. The third one planned the integration and the
rollout.

## What came out

The published figure is an improvement from 80 to 95 percent. The target in the same article
is 97 percent or more. Whether the finished system reached it is not public, and neither is
the exact way of counting. We would rather show both numbers than only the better one.

## What research says

One average can hide a lot. Researchers tested five speech recognition systems from large
companies with interviews from the USA. The average word error rate was "0.35 for black
speakers compared with 0.19 for white speakers"
([Koenecke and others, 2020](https://doi.org/10.1073/pnas.1915768117)). The systems have
changed since then, and the study covers English in five US cities. The lesson still helps:
measure for each group of speakers, and not only over everything.

## Technology

Amazon Transcribe, Amazon Bedrock, AWS Elemental MediaConvert and AWS Step Functions.

## The longer version

[From AI Demo to Enterprise Solutions](https://www.lindamohamed.com/blog/from-ai-prototype-to-enterprise-solution),
on lindamohamed.com.

## Read next

- [What each part of a video pipeline costs](https://incredible-consulting.org/builds/ai-film-crew/)
- [The three-step method](https://incredible-consulting.org/method/three-workshop-method/)

## Sources

Checked on 2 January 2027, against the abstract and not the whole paper.

1. Koenecke, A., Nam, A., Lake, E., Nudell, J., Quartey, M., Mengesha, Z., Toups, C.,
   Rickford, J. R., Jurafsky, D. and Goel, S. (2020).
   [Racial disparities in automated speech recognition](https://doi.org/10.1073/pnas.1915768117).
   Proceedings of the National Academy of Sciences.
