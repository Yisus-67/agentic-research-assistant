# Design Choices

## Why rule-based planning
A rule-based planner keeps the project easy to test and explain. You can later replace it with a real model.

## Why bounded turns
Bounded execution prevents runaway loops and makes the agent safer.

## Why trace logging
The trace makes it easier to inspect decisions and justify why the agent stopped.

## Why human escalation
Human intervention is included so the agent does not continue after repeated failures or when the request is risky.
