# SQL Server Performance Tuning Course Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Create a hands-on SQL Server performance-tuning course for learners who already know basic SQL and need to diagnose, tune, and monitor SQL Server performance problems.

**Architecture:** The course will live in a new course folder with one lesson folder per topic. Each lesson will have `lesson.md`, `exercise.md`, and `answer.md`. Lessons will be lab-oriented: the exercise file will present a tuning scenario, diagnostic evidence, and questions; the answer file will explain the diagnosis and remediation. This keeps the course practical while still supporting interview-style review.

**Tech Stack:** Markdown course files, SQL Server concepts, T-SQL scripts, query plan and performance diagnostics.

---

### Task 1: Add the course index and overview

**Files:**
- Modify: `catalog.md`
- Create: `sql-server-performance-tuning/course.md`

- [ ] **Step 1: Update the catalog**

```md
# Catalog

- python-practical -> python-practical
- go-practical -> go-practical
- system-design-intro -> system-design-intro
- sql-server-performance-tuning -> sql-server-performance-tuning
```

- [ ] **Step 2: Write the course overview**

```md
# SQL Server Performance Tuning

## Overview
This course teaches SQL Server performance tuning for learners who already know basic SQL. It covers monitoring, diagnosis, query and index changes, and ongoing performance practices through hands-on labs, diagnostic questions, and case studies.

## Lessons
1. lessons/01-tuning-workflow-baseline
2. lessons/02-monitoring-capture-tools
3. lessons/03-wait-stats-bottlenecks
4. lessons/04-cpu-memory-diagnosis
5. lessons/05-locking-blocking-concurrency
6. lessons/06-query-plans-analysis
7. lessons/07-index-design-maintenance
8. lessons/08-query-rewrites-remediation
9. lessons/09-ongoing-monitoring-alerting
10. lessons/10-case-studies-capstone
```

- [ ] **Step 3: Verify the files exist**

Run:
```powershell
Get-ChildItem catalog.md, sql-server-performance-tuning\course.md
```
Expected: both files are listed.

- [ ] **Step 4: Commit**

```powershell
git add catalog.md sql-server-performance-tuning/course.md
git commit -m "Add SQL Server tuning course index"
```

### Task 2: Scaffold the lesson folders

**Files:**
- Create: `sql-server-performance-tuning/lessons/01-tuning-workflow-baseline/lesson.md`
- Create: `sql-server-performance-tuning/lessons/01-tuning-workflow-baseline/exercise.md`
- Create: `sql-server-performance-tuning/lessons/01-tuning-workflow-baseline/answer.md`
- Create: `sql-server-performance-tuning/lessons/01-tuning-workflow-baseline/lab.sql`
- Create: `sql-server-performance-tuning/lessons/02-monitoring-capture-tools/lesson.md`
- Create: `sql-server-performance-tuning/lessons/02-monitoring-capture-tools/exercise.md`
- Create: `sql-server-performance-tuning/lessons/02-monitoring-capture-tools/answer.md`
- Create: `sql-server-performance-tuning/lessons/02-monitoring-capture-tools/lab.sql`
- Create: `sql-server-performance-tuning/lessons/03-wait-stats-bottlenecks/lesson.md`
- Create: `sql-server-performance-tuning/lessons/03-wait-stats-bottlenecks/exercise.md`
- Create: `sql-server-performance-tuning/lessons/03-wait-stats-bottlenecks/answer.md`
- Create: `sql-server-performance-tuning/lessons/03-wait-stats-bottlenecks/lab.sql`
- Create: `sql-server-performance-tuning/lessons/04-cpu-memory-diagnosis/lesson.md`
- Create: `sql-server-performance-tuning/lessons/04-cpu-memory-diagnosis/exercise.md`
- Create: `sql-server-performance-tuning/lessons/04-cpu-memory-diagnosis/answer.md`
- Create: `sql-server-performance-tuning/lessons/04-cpu-memory-diagnosis/lab.sql`
- Create: `sql-server-performance-tuning/lessons/05-locking-blocking-concurrency/lesson.md`
- Create: `sql-server-performance-tuning/lessons/05-locking-blocking-concurrency/exercise.md`
- Create: `sql-server-performance-tuning/lessons/05-locking-blocking-concurrency/answer.md`
- Create: `sql-server-performance-tuning/lessons/05-locking-blocking-concurrency/lab.sql`
- Create: `sql-server-performance-tuning/lessons/06-query-plans-analysis/lesson.md`
- Create: `sql-server-performance-tuning/lessons/06-query-plans-analysis/exercise.md`
- Create: `sql-server-performance-tuning/lessons/06-query-plans-analysis/answer.md`
- Create: `sql-server-performance-tuning/lessons/06-query-plans-analysis/lab.sql`
- Create: `sql-server-performance-tuning/lessons/07-index-design-maintenance/lesson.md`
- Create: `sql-server-performance-tuning/lessons/07-index-design-maintenance/exercise.md`
- Create: `sql-server-performance-tuning/lessons/07-index-design-maintenance/answer.md`
- Create: `sql-server-performance-tuning/lessons/07-index-design-maintenance/lab.sql`
- Create: `sql-server-performance-tuning/lessons/08-query-rewrites-remediation/lesson.md`
- Create: `sql-server-performance-tuning/lessons/08-query-rewrites-remediation/exercise.md`
- Create: `sql-server-performance-tuning/lessons/08-query-rewrites-remediation/answer.md`
- Create: `sql-server-performance-tuning/lessons/08-query-rewrites-remediation/lab.sql`
- Create: `sql-server-performance-tuning/lessons/09-ongoing-monitoring-alerting/lesson.md`
- Create: `sql-server-performance-tuning/lessons/09-ongoing-monitoring-alerting/exercise.md`
- Create: `sql-server-performance-tuning/lessons/09-ongoing-monitoring-alerting/answer.md`
- Create: `sql-server-performance-tuning/lessons/09-ongoing-monitoring-alerting/lab.sql`
- Create: `sql-server-performance-tuning/lessons/10-case-studies-capstone/lesson.md`
- Create: `sql-server-performance-tuning/lessons/10-case-studies-capstone/exercise.md`
- Create: `sql-server-performance-tuning/lessons/10-case-studies-capstone/answer.md`
- Create: `sql-server-performance-tuning/lessons/10-case-studies-capstone/lab.sql`

- [ ] **Step 1: Create the folder tree**

Use the shared format with one lesson folder per topic.

- [ ] **Step 2: Verify the lesson folders exist**

Run:
```powershell
Get-ChildItem sql-server-performance-tuning\lessons -Directory
```
Expected: ten lesson directories.

- [ ] **Step 3: Commit**

```powershell
git add sql-server-performance-tuning/lessons
git commit -m "Scaffold SQL Server tuning lessons"
```

### Task 3: Write lesson content and lab scripts

**Files:**
- Modify: `sql-server-performance-tuning/lessons/*/lesson.md`
- Modify: `sql-server-performance-tuning/lessons/*/exercise.md`
- Modify: `sql-server-performance-tuning/lessons/*/answer.md`
- Modify: `sql-server-performance-tuning/lessons/*/lab.sql`

- [ ] **Step 1: Fill in lesson content**

Use the lesson sequence from the plan:
- tuning workflow and baseline thinking
- monitoring and capture tools
- wait stats and bottleneck identification
- CPU and memory diagnosis
- locking, blocking, and concurrency
- query plans and execution analysis
- index design and maintenance
- query rewrites and remediation
- ongoing monitoring and alerting
- case studies and capstone lab

- [ ] **Step 2: Add lab scenarios**

Each lab should present:
- a symptom
- a small SQL script or evidence snippet
- specific tuning questions
- a remediation task

- [ ] **Step 3: Add answer guidance**

Each answer file should explain:
- the likely diagnosis
- the performance evidence to look for
- the tuning fix or next step
- when the issue should be escalated or monitored

- [ ] **Step 4: Commit**

```powershell
git add sql-server-performance-tuning/lessons
git commit -m "Add SQL Server tuning lesson content"
```

### Task 4: Review the course for coverage and consistency

**Files:**
- Review: `catalog.md`
- Review: `sql-server-performance-tuning/course.md`
- Review: `sql-server-performance-tuning/lessons/*`

- [ ] **Step 1: Check coverage against the design**

Confirm the course includes:
- monitoring
- wait stats
- CPU and memory diagnosis
- locking and blocking
- query plans
- indexing
- query rewrites
- ongoing monitoring
- case studies

- [ ] **Step 2: Check lab-first flow**

Confirm each lesson has a lab script and evidence-driven exercise, with diagnostic questions as a secondary layer.

- [ ] **Step 3: Commit the final state**

```powershell
git add catalog.md sql-server-performance-tuning
git commit -m "Complete SQL Server tuning course"
```

