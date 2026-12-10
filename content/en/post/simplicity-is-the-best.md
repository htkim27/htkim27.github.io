---
title: "(WIP) Simplicity is the Best: Why Subtracting Matters More Than Adding in Agent Services"
date: "2026-12-11"
description: "How piling on features turned our agent into an unsustainable heavyweight, and how evaluating cost alongside quality led us to strip away nearly half our tools—cutting execution cost while improving reasoning quality."
tags:
  - AI Agent
  - LLM
  - Harness
  - Context Engineering
---

After months of working closely with domain practitioners and implementing intricate domain-specific features one by one, our agent finally hit its target quality metrics. Yet when we handed the product—which took nearly $10 in API spend and a long wait per run—to real users, their reaction was sobering. The output was good enough, they told us, but it felt too heavy and sluggish—so they would rather just use their personal Claude chat. Our carefully engineered architecture had lost out to a general-purpose chat window.

Thanks to coding agents, a week's worth of implementation now takes an hour. Because the cost of adding features has dropped close to zero, our natural reflex whenever an issue surfaces is to append a few more prompt lines or bolt on one more tool. Since March of this year, however, refining an agent service where users collaborate on top of a file system has led me to the exact opposite conclusion: **to build an agent people actually use in production, you have to think just as hard about what to remove as what to add.**

## When the Demo Ends, the Cost of Bloat Arrives

In the early 0-to-1 phase, bolting features on rapidly was the right call. Across the past four years of working with field practitioners, I found that while they knew their pain points well, they rarely knew what concrete form of software support would actually help until they tried it firsthand. Early on, we prototyped ideas into tools hackathon-style, put them straight into practitioners' hands, and used their reactions to find our direction.

The trouble arrived once we moved past demos and started shaping a real service. Every time we handled a new requirement or patched an edge case, another tool definition and control prompt accumulated inside the harness. Before long, the agent carried over 40 initial tools out of the box. As the context grew heavier, per-turn token spend surged—and as inputs lengthened, actual user reports began surfacing cases where the model dropped mid-conversation context (*Lost in the Middle*) or suffered degraded reasoning (*Context Rot*).

A heavy architecture slowed the team down as well. An earlier multi-LLM analysis service we built had followed a similar path: we stacked pipeline stages purely to chase target quality scores until running just three or four hypothesis checks consumed an entire day and substantial API spend. Because even a minor prompt edit required re-running the full evaluation suite, **the complex features we had piled on purely to raise quality became the single largest cost blocking our next experiment.**

## Looking at Cost-to-Quality Together, Not a Single Quality Score

No matter how sophisticated an agent's output is, nobody uses it in practice if the **cost** required to get that output is too high. Cost here means more than the operator's API bill—it includes the waiting time a user endures on every request and the verification resources the team spends on every iteration. Users reached for their lightweight personal Claude instead of our service because that combined cost had crossed their threshold.

From that point on, we stopped looking at a single quality score in isolation. Building on the evaluation system from [my previous post](/en/post/eval-driven-agent-development), we added metrics logging input/output token counts, API spend, and elapsed time for every LLM request. Since most model providers return token usage directly in their API response payloads, recording it in our logger was straightforward. Plotting each version of the agent on a **2D plane of Cost (X-axis) versus Quality Score (Y-axis)** reveals an **optimal boundary (Pareto Frontier)**—the highest quality achievable at any given cost.

![Pulling the peak-quality agent across the acceptable cost threshold in a 2D cost-quality evaluation space](../../assets/pareto_optimization.gif)

*Optimization means pulling the demo-stage peak quality point left across the acceptable cost threshold (User Threshold) without sacrificing quality.*

On this plane, we drew a **cost threshold line (User Threshold)** representing what the service and real users could sustainably tolerate. The peak quality point discovered through iterative demos almost always sits outside (to the right of) this line. Our immediate job was neither piling on more features to push the score higher nor sacrificing quality just to cut cost. **It was optimization: pulling that peak quality point left, inside the threshold, and shifting the frontier itself.**

## An Experiment in Subtracting Context and Tools

To pull our peak point to the left, the first place we examined was the **initial token load** the agent carried like fixed overhead on every single turn—consisting primarily of the system prompt, tool descriptions, and JSON tool schemas defining arguments. During rapid early development without shared conventions, multiple engineers had added tools independently, leaving behind verbose descriptions and overlapping instructions. When we measured the token distribution across all 42 tools, a stark imbalance stood out: **the top 6 argument-heavy tools consumed 20% more initial tokens than the remaining 36 tools combined.**

**First, we used production logs to strip out tools built "just in case."** A telling example was a tool designed to search raw execution logs to recover details of earlier tool calls that had been folded away after context compaction. We had originally added it out of worry—*"What if a user asks about specific compacted details after compaction runs?"*—yet in real user traffic, its invocation rate was **below 0.01%**. An edge-case tool almost nobody used was burning fixed token overhead on every turn of every session. We deleted these bottom-tier tools alongside duplicated prompt instructions and unused schema arguments.

**Second, we moved conditional tools behind lazy disclosure.** Our service included plugin tools that operated only when a specific mode—such as a `Pro mode`—was enabled. Previously, we shipped every one of those descriptions and JSON schemas in the initial context even when the mode was off. We restructured the harness so the agent queries and loads those descriptions and schemas only when the corresponding mode is active. Likewise, for tools tied to specialized skills, we left only a single-line pointer instructing the agent to read the specification on demand.

**Third, we unified and compressed the remaining prompts and schemas in English.** Expressing the same information in Korean consumed up to 20% more tokens than in English. Once we had pared everything down to essential tools and instructions, converting internal prompts and schemas to English trimmed our recurring per-turn baseline cost one step further.

This single pass reduced our initial tool count from **42 to 24**, cutting **initial token volume by roughly 57%** (measured on Opus 5.5) and **overall evaluation task spend by roughly 30%**. Most striking of all was what happened to quality: despite removing nearly half of our tools, **our evaluation metric score did not drop—it actually went up.** Clearing away irrelevant choices and redundant instructions allowed the model to focus more accurately on the core context. Subtraction aimed at lowering cost ended up raising reasoning quality at the same time.

## The Easier It Gets to Add, the More Judgment It Takes to Subtract

Exploring possibilities during the demo phase still benefits from adding ideas quickly, but the moment you transition toward a product real users rely on, **optimization must come before further sophistication.** If you fail to control the cost generated by your context and loop, neither users nor the service can bear the weight—and the engineering team gets trapped behind prohibitive verification costs that stall the next hypothesis.

Now that coding agents can churn out dozens of tools in a single day, adding features is no longer a competitive advantage on its own. The real craft lies in using evaluations and real usage data to decide what stays and what goes. Building an agent product is not a contest of cramming as many capabilities as possible into a finite context window; it comes down to **how much breathing room you leave for the model to focus on reasoning.**

A while ago, while reading Man-soo Park's book *That Is How I Learned to Work, and That Is How I Finished Working* (*그렇게 일을 배웠고, 그렇게 일을 마쳤다*), an idea stayed with me: **subtracting can actually be the shortest path to innovation.** At the time, I took it simply as general wisdom about product craft. Seeing our costs fall and reasoning quality climb only after we stripped away nearly half our tools made me realize how directly that insight applies to agent engineering. Preserving the core role while relentlessly paring away the non-essential—that, in the end, is what separates a system stuck at the demo stage from a product people use every day.
