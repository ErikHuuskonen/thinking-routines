---
name: five-whys
description: Find the root cause of a concrete problem by asking "why?" repeatedly until you reach a cause you can act on. Use for incidents, recurring failures and process problems.
tags: [root-cause, problem-solving]
---

# Five Whys

## Purpose

Move from a visible symptom to a cause that can actually be fixed, so that the fix prevents the problem from
recurring instead of patching the symptom.

## When not to use

- The problem has many independent causes at once (use a cause map instead).
- There is no concrete, observed problem yet, only a vague worry.

## Input

- One concrete problem that has happened: what, where, when.

## Steps

1. What exactly happened, stated as one observable fact?
   Done when: the statement contains no explanation or blame, only what was observed.
2. Why did the previous answer happen?                 → steps/02-ask-why.md
   REPEAT 2 UNTIL the cause is one we can act on and that would prevent the problem (MAX 7)
3. Read the chain backwards, joining the answers with "therefore": does every link hold?
   IF no GOTO 2 (MAX 2)
4. What single change removes this cause?
   Done when: the change has an owner and can be checked.
5. How will we know the change worked?

## Output

A chain `problem → why 1 → … → root cause`, then the change, its owner and the check, in a short table.
