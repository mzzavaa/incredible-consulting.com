---
title: "One Video Pipeline, Four Projects"
page_title: "AI Video Analysis on AWS: One Pipeline, Four Projects"
description: "A prototype that reads a video became the base for four customer projects. What stayed the same, and what had to change each time."
weight: 10
draft: false
image: "img/mood/prism.webp"
eyebrow: "Industry: media and events"
headline_2: "Same base, different limits."
---

In 2024 Linda built a prototype to answer one question: can a computer watch a video and
write down what is in it? It was meant to end there. Then companies saw the demo, and
four customer projects came out of it over the next twelve months.

## The situation

The four customers wanted different things:

- **[News](/projects/news-from-a-smartphone/):** a transcript, name tags and recognised
  logos for reporters who film with a phone.
- **[Races](/projects/highlights-from-races/):** highlights, shortly after the race.
- **[Broadcasting](/projects/transcripts-for-broadcasting/):** better transcripts, and clips
  for several platforms.
- **Event videos:** films cut automatically from templates, ready for social media. Little
  more than that is public about the fourth project, so it has no page of its own.

## What made it hard

The demo worked for everybody. That was the risk. A demo shows that something is possible,
and it says nothing about how good it has to be for one particular customer. An error in a
news transcript and an error in an event film do not cost the same.

## What was built

{{< slide src="projects-pipeline" alt="Diagram of the pipeline. An upload to Amazon S3 starts AWS Elemental MediaConvert, which makes a smaller copy, the sound and single frames. Amazon Transcribe writes down what is said and Amazon Rekognition recognises what is shown. Amazon Bedrock combines both into a summary, metadata and rules. MediaConvert renders the finished videos. AWS Step Functions runs the steps in order. Below, what changed per project: news needed journalistic checks and clear responsibility, races needed several cameras and delivery in minutes, broadcasting needed a quality threshold and existing workflows, event videos needed templates and social media formats." caption="The upper half stayed the same in all four projects. The lower half is what each customer changed." >}}

1. Somebody uploads a video. The upload starts everything else.
2. The video is made smaller, and the sound and single frames are taken out of it. The later
   steps work with these.
3. One service writes down what is said. Another one recognises what can be seen.
4. A language model puts both together: a summary, structured metadata, and the rules of the
   customer's field.
5. The finished videos are rendered.

One service runs all steps in order and shows each of them. When something fails, you
can see where.

## What was decided, and why

**The base stays, the settings change.** What was different from customer to customer was
the configuration and the purpose, not the pipeline.

**Questions first, building later.** Each project went through three workshops with
time in between, the same ones that are described in
[the three-step method](https://incredible-consulting.org/method/three-workshop-method/).
That time was for talking to users and testing with real material.

## What came out

| | |
|---|---|
| The prototype | about 2 minutes of processing and about EUR 0.36 per video |
| Tested with | videos of 5 to 10 minutes, later more than 60 |
| Customer projects from it | four |

The time and the cost belong to the prototype, not to the customers' systems.
Running costs of the four projects are not public.

## What Linda would do differently

Linda later built their own, larger version of this pipeline and wrote down what to change.
It took a frame every two seconds, and most of those frames looked nearly the same. Picking
frames only when the scene changes would need far fewer, and the image recognition would
cost less.

## Technology

Amazon S3, AWS Elemental MediaConvert, Amazon Transcribe, Amazon Rekognition, Amazon Bedrock
and AWS Step Functions.

## The longer version

- [From AI Demo to Enterprise Solutions](https://www.lindamohamed.com/blog/from-ai-prototype-to-enterprise-solution):
  the prototype and the projects
- [How I Built an AI Film Crew on AWS](https://www.lindamohamed.com/blog/how-I-built-an-AI-film-crew-on-aws):
  Linda's own version, with code examples. The full code is not public yet.

## Read next

- [An AI film crew on AWS, the version Linda built next](https://incredible-consulting.org/builds/ai-film-crew/)
- [The three-step method](https://incredible-consulting.org/method/three-workshop-method/)
