# System Design Intro Course Design

## Goal
Create a chat-first system design course for true beginners to distributed systems. The course should teach concepts through adaptive questioning and only advance when the learner demonstrates understanding with repeated correct answers.

## Audience
- Learners who are new to system design
- Learners who want a fundamentals-first introduction before interview-style practice
- Learners who prefer conversational tutoring over coding exercises

## Scope
Include:
- What system design is
- Core vocabulary and mental models
- Core components such as APIs, databases, caches, queues, workers, and load balancers
- Basic tradeoffs such as latency, throughput, availability, consistency, reliability, and cost
- Common design scenarios such as URL shorteners, chat apps, feeds, uploads, and notifications
- Interview-style follow-up questions after the foundations

Exclude:
- Programming exercises
- Framework-specific implementation
- Deep database internals
- Low-level networking internals
- Advanced distributed systems theory beyond the introductory level

## Course Shape
Use a multi-module structure with concept-driven lessons.

Proposed lesson order:
1. What system design is
2. Requirements and tradeoffs
3. Core components
4. APIs and service boundaries
5. Databases and storage
6. Caching and performance
7. Messaging and async processing
8. Reliability and failure handling
9. Observability and operations
10. Scenario practice
11. Interview-style review

## Teaching Model
The course is not code-first. It is a chat-first tutor that:
- asks one question at a time
- adapts follow-up questions based on the learner’s answer
- keeps asking until the learner shows understanding
- uses simpler prompts first and deeper prompts only after mastery is demonstrated

## Mastery Rule
Each concept should require consecutive correct answers before the tutor moves on.

Recommended rule:
- require 3 correct answers in a row for a concept
- a weak or incorrect answer resets the streak for that concept
- follow-up prompts should get simpler before they get harder

This rule is the core of the course. The course content should be written to support it.

## Course Materials
Because the course is chat-first, each lesson should contain:
- a lesson overview that explains the concept
- a prompt bank of questions the tutor can ask
- answer guidance that describes what counts as correct, partial, or incorrect understanding

No code files are needed.

## Structure Requirements
Each course should follow the shared repo format:
- `course.md` for overview and lesson order
- `lessons/<lesson-id>/lesson.md`
- `lessons/<lesson-id>/exercise.md`
- `lessons/<lesson-id>/answer.md`
- `catalog.md` as the root index

## Validation
Before considering the course complete:
- Confirm the course folder name is short, hyphenated, and unique
- Confirm every lesson has lesson, exercise, and answer files
- Confirm the catalog points to the new course folder
- Confirm each lesson’s prompts and answer guidance support adaptive questioning and mastery gating

