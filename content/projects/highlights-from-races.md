---
title: "Highlights from Races"
page_title: "Automatic Sports Highlights from Several Cameras"
description: "Several fixed cameras, athletes in motion, and a video that should be ready within minutes. Before building, one question: do the athletes want it?"
weight: 30
draft: false
image: "img/mood/tourbillon.webp"
eyebrow: "Industry: sports"
headline_2: "Ready within minutes."
---

Several cameras film a race. Somewhere in all that footage are the moments people want to see
again. This project was about finding and cutting them without a person at the editing desk.

## The situation

A company in sports saw Linda's [prototype](/projects/one-video-pipeline/) and asked if it
could make highlights from races. It was a new customer with a different way of working. The
technical base was the same.

## What made it hard

- **Several cameras.** The same moment is in several videos. They have to be
  lined up before anything can be cut.
- **People in motion.** The system has to find the athletes and follow them.
- **Time.** The video had to be ready within minutes.
- **Nobody knew yet if it was wanted.** Whether the athletes care is a question no prototype
  answers.

## What was built

{{< slide src="projects-races-flow" alt="Diagram from left to right. Several fixed cameras feed a step that synchronises them, so that the same moment is found in every picture. The next step detects and tracks the athletes. The next one chooses and cuts automatically. The result is a highlight. A line below runs from filmed to delivered, with the limit: delivery within minutes." caption="The steps that had to work, simplified. The number of cameras in the drawing is only an example." >}}

The prototype took several camera feeds from real races. It had to show two things: that the
athletes are detected, and that a video can be cut automatically from the result.

## What was decided, and why

**First the limits, then the system.** The first workshop wrote down what the user gets, an
automatically edited video, and two limits: the cameras do not move, and delivery takes
minutes.

**Test with real races before the second workshop.** In the gap the team recorded real
footage, tested if the cameras can be synchronised, and asked if the athletes care.

**Improve it with what really happens.** Between the second and third workshop the
prototype was changed after looking at how it performed.

## What came out

The third workshop was about deployment and how to roll it out. How fast the system is in
numbers, how many athletes it finds, and whether it is in use today is not public.

## What research says

This can be done, at least in some sports. Researchers built a system for golf that
combines the reactions of players, the crowd and the commentator. It was shown at a major
tournament, "successfully extracting highlights from live video streams over four consecutive
days" ([Merler and others, 2017](https://arxiv.org/abs/1707.07075)). Golf is not a race. Their
method also listens to a commentator and a cheering crowd, and a race may have neither.

## Technology

The same services as in [the pipeline](/projects/one-video-pipeline/), set up for several
cameras at once. Which model tracks the athletes is not public.

## Read next

- [An AI film crew on AWS](https://incredible-consulting.org/builds/ai-film-crew/)
- [The three-step method](https://incredible-consulting.org/method/three-workshop-method/)

## Sources

Checked on 2 January 2027, against the abstract and not the whole paper.

1. Merler, M., Joshi, D., Nguyen, Q.-B., Hammer, S., Kent, J., Smith, J. R. and
   Feris, R. S. (2017).
   [Automatic Curation of Golf Highlights using Multimodal Excitement Features](https://arxiv.org/abs/1707.07075).
   arXiv:1707.07075.
