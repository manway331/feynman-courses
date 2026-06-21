# SQL Server Performance Tuning Course Design

## Goal
Create a hands-on SQL Server performance-tuning course for learners who already know basic SQL. The course should teach monitoring, diagnosis, query and index changes, and ongoing performance practices through realistic lab exercises, diagnostic prompts, and case studies.

## Audience
- Learners who already understand basic SQL
- Learners who need to diagnose and fix SQL Server performance issues
- Learners who want practical tuning skills for real systems and interviews

## Scope
Include:
- Tuning workflow and mindset
- Monitoring and baseline collection
- Wait stats and bottleneck identification
- CPU and memory diagnosis
- Locking, blocking, and concurrency diagnosis
- Query plan analysis
- Index design and index maintenance decisions
- Query rewrites and remediation patterns
- Ongoing monitoring and alerting practices
- Case-study-style review

Exclude:
- Basic SQL syntax and query fundamentals
- SQL Server installation and administration basics
- Advanced internals beyond what is needed for practical tuning
- Non-SQL Server database engines

## Course Shape
Use a multi-module structure so the learner can build from diagnosis foundations to remediation and monitoring.

Proposed lesson order:
1. Tuning workflow and baseline thinking
2. Monitoring and capture tools
3. Wait stats and bottleneck identification
4. CPU and memory diagnosis
5. Locking, blocking, and concurrency
6. Query plans and execution analysis
7. Index design and index maintenance
8. Query rewrites and remediation
9. Ongoing monitoring and alerting
10. Case studies and capstone lab

## Exercise Model
Use SQL-script-based labs as the primary format.

Each lesson should include:
- a short concept explanation
- a lab scenario with a tuning problem
- one or more SQL scripts the learner can inspect or modify
- diagnostic questions to confirm understanding
- an answer guide that explains the root cause and fix

## Teaching Model
The course should be practical and problem-driven:
- present a symptom
- ask the learner to inspect evidence
- have the learner identify likely causes
- ask the learner to propose a fix
- compare that answer to the expected diagnosis

The lessons should support both self-study and interview-style review.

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
- Confirm the lesson set covers diagnosis, remediation, and ongoing monitoring

