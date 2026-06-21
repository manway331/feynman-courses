# System Design Intro Course Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Create a chat-first system design course for true beginners that teaches fundamentals through adaptive questioning and mastery gating.

**Architecture:** The course will live in a new course folder with one lesson folder per concept. Each lesson will have `lesson.md`, `exercise.md`, and `answer.md`. The material will be conversational rather than code-first: `exercise.md` will hold question prompts, and `answer.md` will explain what counts as correct, partial, or incorrect. The tutor logic itself is not implemented in code here; the course content is structured to support repeated questions and progression rules.

**Tech Stack:** Markdown course files, shared Feynman course format, adaptive chat-based questioning model.

---

### Task 1: Add the course index and overview

**Files:**
- Modify: `catalog.md`
- Create: `system-design-intro/course.md`

- [ ] **Step 1: Update the catalog**

```md
# Catalog

- python-practical -> python-practical
- go-practical -> go-practical
- system-design-intro -> system-design-intro
```

- [ ] **Step 2: Write the course overview**

```md
# System Design Intro

## Overview
This course teaches system design from first principles. It is chat-first, fundamentals-first, and uses repeated question-and-answer checks instead of programming exercises.

## Lessons
1. lessons/01-what-system-design-is
2. lessons/02-requirements-and-tradeoffs
3. lessons/03-core-components
4. lessons/04-apis-and-service-boundaries
5. lessons/05-databases-and-storage
6. lessons/06-caching-and-performance
7. lessons/07-messaging-and-async-processing
8. lessons/08-reliability-and-failure-handling
9. lessons/09-observability-and-operations
10. lessons/10-scenario-practice
11. lessons/11-interview-review
```

- [ ] **Step 3: Verify the files exist**

Run:
```powershell
Get-ChildItem catalog.md, system-design-intro\course.md
```
Expected: both files are listed.

- [ ] **Step 4: Commit**

```powershell
git add catalog.md system-design-intro/course.md
git commit -m "Add system design intro course index"
```

### Task 2: Scaffold the lesson folders

**Files:**
- Create: `system-design-intro/lessons/01-what-system-design-is/lesson.md`
- Create: `system-design-intro/lessons/01-what-system-design-is/exercise.md`
- Create: `system-design-intro/lessons/01-what-system-design-is/answer.md`
- Create: `system-design-intro/lessons/02-requirements-and-tradeoffs/lesson.md`
- Create: `system-design-intro/lessons/02-requirements-and-tradeoffs/exercise.md`
- Create: `system-design-intro/lessons/02-requirements-and-tradeoffs/answer.md`
- Create: `system-design-intro/lessons/03-core-components/lesson.md`
- Create: `system-design-intro/lessons/03-core-components/exercise.md`
- Create: `system-design-intro/lessons/03-core-components/answer.md`
- Create: `system-design-intro/lessons/04-apis-and-service-boundaries/lesson.md`
- Create: `system-design-intro/lessons/04-apis-and-service-boundaries/exercise.md`
- Create: `system-design-intro/lessons/04-apis-and-service-boundaries/answer.md`
- Create: `system-design-intro/lessons/05-databases-and-storage/lesson.md`
- Create: `system-design-intro/lessons/05-databases-and-storage/exercise.md`
- Create: `system-design-intro/lessons/05-databases-and-storage/answer.md`
- Create: `system-design-intro/lessons/06-caching-and-performance/lesson.md`
- Create: `system-design-intro/lessons/06-caching-and-performance/exercise.md`
- Create: `system-design-intro/lessons/06-caching-and-performance/answer.md`
- Create: `system-design-intro/lessons/07-messaging-and-async-processing/lesson.md`
- Create: `system-design-intro/lessons/07-messaging-and-async-processing/exercise.md`
- Create: `system-design-intro/lessons/07-messaging-and-async-processing/answer.md`
- Create: `system-design-intro/lessons/08-reliability-and-failure-handling/lesson.md`
- Create: `system-design-intro/lessons/08-reliability-and-failure-handling/exercise.md`
- Create: `system-design-intro/lessons/08-reliability-and-failure-handling/answer.md`
- Create: `system-design-intro/lessons/09-observability-and-operations/lesson.md`
- Create: `system-design-intro/lessons/09-observability-and-operations/exercise.md`
- Create: `system-design-intro/lessons/09-observability-and-operations/answer.md`
- Create: `system-design-intro/lessons/10-scenario-practice/lesson.md`
- Create: `system-design-intro/lessons/10-scenario-practice/exercise.md`
- Create: `system-design-intro/lessons/10-scenario-practice/answer.md`
- Create: `system-design-intro/lessons/11-interview-review/lesson.md`
- Create: `system-design-intro/lessons/11-interview-review/exercise.md`
- Create: `system-design-intro/lessons/11-interview-review/answer.md`

- [ ] **Step 1: Create the folder tree**

Use one lesson folder per concept.

- [ ] **Step 2: Verify the lesson folders exist**

Run:
```powershell
Get-ChildItem system-design-intro\lessons -Directory
```
Expected: eleven lesson directories.

- [ ] **Step 3: Commit**

```powershell
git add system-design-intro/lessons
git commit -m "Scaffold system design intro lessons"
```

### Task 3: Write lesson content and prompt banks

**Files:**
- Modify: `system-design-intro/lessons/*/lesson.md`
- Modify: `system-design-intro/lessons/*/exercise.md`
- Modify: `system-design-intro/lessons/*/answer.md`

- [ ] **Step 1: Fill in the lessons**

Each lesson should explain one concept set:
- what system design is
- requirements and tradeoffs
- core components
- APIs and service boundaries
- databases and storage
- caching and performance
- messaging and async processing
- reliability and failure handling
- observability and operations
- scenario practice
- interview review

- [ ] **Step 2: Add question prompts**

Each exercise file should contain multiple questions the tutor can ask. The questions should start simple and move toward application.

- [ ] **Step 3: Add answer guidance**

Each answer file should describe:
- what counts as a correct answer
- what counts as a partial answer
- what should reset the mastery streak

- [ ] **Step 4: Commit**

```powershell
git add system-design-intro/lessons
git commit -m "Add system design intro lesson content"
```

### Task 4: Review the course for mastery-gated flow

**Files:**
- Review: `catalog.md`
- Review: `system-design-intro/course.md`
- Review: `system-design-intro/lessons/*`

- [ ] **Step 1: Check course coverage**

Confirm the course includes:
- conceptual foundations
- components and boundaries
- performance and tradeoffs
- reliability and observability
- scenario practice
- interview review

- [ ] **Step 2: Check mastery gating support**

Confirm each lesson has enough prompts and answer guidance to support repeated questions until three consecutive correct answers are achieved.

- [ ] **Step 3: Commit the final state**

```powershell
git add catalog.md system-design-intro
git commit -m "Complete system design intro course"
```

