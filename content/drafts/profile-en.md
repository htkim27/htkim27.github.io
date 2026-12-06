---
title: Profile
description: Career, research, and product engineering experience of Hyuntak Kim, AI Research Engineer.
tags:
  - career
---
# HYUNTAK KIM · AI Research Engineer

[gusxkr1126@gmail.com](mailto:gusxkr1126@gmail.com) · [GitHub](https://github.com/htkim27) · [LinkedIn](https://www.linkedin.com/in/hyuntak-kim-7b633b2aa) · [Blog](https://htkim27.github.io/en/) · Seoul, South Korea

---
## Experience

### CJ Group · AI Engineer
*2024.03 — Present* · Seoul, South Korea
- In-house AI research organization at CJ Corporation, a global lifestyle conglomerate (~40 members as of 2025; CJ Group revenue KRW 45T / ~$30B)
- Research and develop LLM and Agent-based solutions driving AI Transformation (AX) across entertainment subsidiaries (CJ ENM, Studio Dragon)

#### 1. SCRIPTo — AI Agent Solution for Scriptwriters & Producers (CJ ENM, Studio Dragon)
- **Impact**: Deployed service to **14 active in-house producers** ('26); **2 scripts** developed with SCRIPTo currently undergoing official broadcast greenlight review
- **Role**: Designed core agent harness, automated evaluation framework, and beta production deployment & operations
	- Proposed and built an **Assistant-style collaborative writing UX demo** grounded in writer and producer workflows, adopted as the core product direction
	- Designed a custom **Agent Harness** and embedded domain-specific writing tools and production know-how as modular **Skills**
	- Built an automated eval pipeline and team-facing **Evaluator Console**, establishing pre-release regression gates for model and harness updates ([W1](https://htkim27.github.io/en/post/eval-driven-agent-development))
	- Owned AWS and on-premise deployments, built an **operational monitoring dashboard**, and managed live user bug triage and resolution

#### 2. SCRIPTy — AI Script Analysis for Investment Evaluation (CJ ENM)
- **Impact**: Analyzed **100+ real drama scripts** in production investment reviews ('25–'26); core summarization architecture published at **ACL 2025 Main Track** ([P1](https://aclanthology.org/2025.acl-long.500/))
- **Role**: Researched and built narrative-specialized **Context Engineering** for long-context (>10K tokens) script investment evaluation
	- **Context Engineering**: Mitigated **Context Rot** in open-source LLMs (Llama, Cohere) through narrative-specialized **Context Summarization** research
	- **Multi-LLM Workflow**: Engineered a hierarchical evaluation pipeline (LangGraph) extracting structured summaries, events, and character graphs to ground investment scoring against internal criteria

- **Research & IP**: Co-authored **ACL 2025 Main Track** paper (co-first author) and filed **8 KR/US patents** (1 granted) on core content AI algorithms

---

### OnomaAI · AI Team Lead & Board Member
*2022.07 — 2024.02* · Seoul, South Korea
- Generative AI content-tech startup (~11 members as of 2024; KRW 1B Pre-A funding · TIPS program selected)
- Led AI solution R&D end-to-end and delivered technical IR and pre-sales presentations for fundraising and external outreach

#### [TooToon](https://tootoon.ai/ko) — Webtoon Storyboarding & Sketch Generation Solution
- **Impact**: Winner of **CES 2024 Innovation Award** ([Press](https://www.sisajournal.com/news/articleView.html?idxno=276769)); adopted in production workflows by independent creators and B2B webtoon studios
- **Role**: Built end-to-end multimodal AI features from text/image model training to production multi-model serving backend
	- **Story & Synopsis Generation**: Fine-tuned **Llama 2** sLLM and built training data pipelines specialized for webtoon storytelling
	- **Automated Prompt Extraction**: Built a **KoBERT**-based POS/NER pipeline translating natural-language script cues into image generation prompts
	- **Creator Personalization**: Built a no-code **Stable Diffusion LoRA** training platform enabling non-technical artists to train custom character styles
	- **Multi-Model Serving**: Designed and deployed a **FastAPI** multi-model inference backend for production text and image generation

- **Research & IP**: Granted **3 KR patents** on prompt and generation data pipelines; co-authored **IEEE BigComp 2023** paper ([P2](https://ieeexplore.ieee.org/document/10066714))

---
## Education

- **Yonsei University, College of Computing** · M.S. in Digital Analytics | *2022.03 — 2024.02*
  - Thesis: *Korean Synopsis Generation Model Training and Instruction Tuning* — [dCollection](https://dcollection.yonsei.ac.kr/srch/srchDetail/000000552620)
- **Yonsei University, College of Commerce and Economics** · B.A. in Economics (Double Major in History) | *2016.03 — 2022.02*

---
## Projects & Writing

### Projects
- **[RoboSpine](https://github.com/htkim27/robospine) — Evidence-Based Robot-Use Harness Research & Framework** | *2026.11 — Present*
  - Archiving and primary-source verifying 20+ frontier-model robot-use harnesses across core axes (action, memory, verify, safety, cost) to design a training-free, ablation-backed minimal core + plugin framework
- **[Trend Monitor](https://github.com/htkim27/trend-monitor) — Daily Automated Robotics & AI Agent Briefing System** | *2026.11 — Present*
  - Built a lightweight, zero-DB automated pipeline collecting 36 global sources (arXiv, research labs, GitHub) daily, merging into events, ranking 7-day surge topics, and publishing unattended to web & Google Workspace
- **[Omni-IoT](https://github.com/htkim27/omni-iot) — Local Offline Voice-Controlled AI Agent** | *2026.09*
  - Reduced voice-to-voice response latency from **8–12s to 2.68s** on a 16GB VRAM consumer PC via `llama.cpp` GPU layer offloading and concurrent LLM–TTS streaming ([W2](https://htkim27.github.io/en/post/omni-iot_v2v-latency-optimization))

### Writing
- **[W1]** **[Building an AI Agent Evaluation System: Lessons from Starting Too Big and Scaling Incrementally](https://htkim27.github.io/en/post/eval-driven-agent-development)** | *2026.09*
  - Postmortem of production eval failures and practical Eval-Driven Development workflow using Git-commit runtime comparison and an Evaluator Console visualizing execution transcripts and grading rationales
- **[W2]** **[Building Jarvis on a Home PC: Fixing Painful Conversation Latency](https://htkim27.github.io/en/post/omni-iot_v2v-latency-optimization)** | *2026.09*
  - Engineering deep dive on profiling and eliminating end-to-end voice agent bottlenecks across local LLM GPU offloading and sentence-level streaming TTS

---
## Technical Stack

- **LLM & Agent**: Multi-Agent Orchestration (LangGraph), Custom Agent Harness & Skills, Context Engineering, Evaluation (LLM-as-Judge, Evaluator Console), Guardrails
- **Modeling & Training**: sLLM Fine-tuning (Llama 2/3, Instruction Tuning), LoRA (Stable Diffusion), NER/NLP (KoBERT), PyTorch
- **Serving & Engineering**: Python, FastAPI, vLLM, llama.cpp, Docker, AWS

---
## Publications & Patents

### Refereed Conference Papers
- **[P1]** **Hyuntak Kim**\* and Byung-Hak Kim\* (2025). “NexusSum: hierarchical LLM agents for long-form narrative summarization”. In: *Proceedings of the 63rd Annual Meeting of the Association for Computational Linguistics (ACL 2025)*. (`Main Track`, `*equal contribution`) — [ACL Anthology](https://aclanthology.org/2025.acl-long.500/) · [Presentation](https://www.youtube.com/watch?v=wB7TDnWc2mw)
- **[P2]** Park, Sooyeon, Hyunseo Park, **Hyuntak Kim**, Yongsang Yoo, and Min Song (2023). “Jobicon: A Job Icon Dataset for Concept Recognition by Understanding Compositionality”. In: *Proceedings of the 2023 IEEE International Conference on Big Data and Smart Computing (BigComp 2023)*, pp. 248–255. — [IEEE Xplore](https://ieeexplore.ieee.org/document/10066714)

### Patents — CJ
- **Hyuntak Kim**, SeUn Park, and Byung-Hak Kim (2025). “NexusSum: Hierarchical LLM Agents for Long-Form Narrative Summarization”. *US Patent App. 63/766,386*.
- **Hyuntak Kim**, SeUn Park, and Byung-Hak Kim (2025). “Method, Device and Program for Summarizing Text Contents Using Multiple Large Language Model Agents”. *KR Patent App. 10-2025-0042327*. — [KIPRIS](https://doi.org/10.8080/1020250042327)
- YeEun Chun, DongIl Shin, **Hyuntak Kim**, SeUn Park, and Byung-Hak Kim (2025). “Method for Scoring Natural Language Process Model-Generated Responses Using Multiple Large Language Model Agents and System Therefor”. *KR Patent App. 10-2025-0043262*. — [KIPRIS](https://doi.org/10.8080/1020250043262)
- DongIl Shin, **Hyuntak Kim**, SeUn Park, and Byung-Hak Kim (2025). “Method for Providing Script Analysis Service Using Multi-Agent and System Therefor”. *KR Patent App. 10-2025-0046841*. — [KIPRIS](https://doi.org/10.8080/1020250046841)
- Byung-Hak Kim, JaeWoo Son, KyongMook Lim, **Hyuntak Kim**, YeEun Chun, and SeUn Park (2024). “Method for Generating Summary Content Using Voice Recognition and Summary Technology and System for the Same”. *KR Patent 10-2973714* (`Registered`; App. 10-2024-0084683). — [KIPRIS](https://doi.org/10.8080/1020240084683)
- Byung-Hak Kim, JaeWoo Son, KyongMook Lim, **Hyuntak Kim**, YeonSeok Jeong, and SeUn Park (2024). “A Retrieval Augmented Generation Based AI System for Efficient Extraction of Sports Highlights from Videos Using Speech Recognition and Motion Detection, and the Method Therefor”. *KR Patent App. 10-2024-0181908*. — [KIPRIS](https://doi.org/10.8080/1020240181908)
- DongIl Shin, YeonSeok Jeong, **Hyuntak Kim**, SeUn Park, and Byung-Hak Kim (2024). “Method, Device and Program for Selecting Optimal Subset of Input Context Data Through Evaluation of Their Combinations and Question Decomposition for Improved Large Language Model Responses”. *KR Patent App. 10-2024-0148740*. — [KIPRIS](https://doi.org/10.8080/1020240148740)
- YeonSeok Jeong, DongIl Shin, **Hyuntak Kim**, SeUn Park, and Byung-Hak Kim (2024). “Method, Device and Program of Iterative Self-Refinement for Long Context Question-Answering Using Retrieval Based Factuality Scores”. *KR Patent App. 10-2024-0148739*. — [KIPRIS](https://doi.org/10.8080/1020240148739)

### Patents — OnomaAI
- Joy Song, Hyewon Yoon, **Hyuntak Kim**, Sooyeon Park, and Jeonghwan Lee (2026). “Device and Method for Generating Learning Data and Device and Method for Generating Prompt using Generated Learning Data”. *KR Patent 10-3007759* (`Registered`; App. 10-2023-0006212). — [KIPRIS](https://doi.org/10.8080/1020230006212)
- Joy Song, Sooyeon Park, Jeonghwan Lee, **Hyuntak Kim**, and Hyewon Yoon (2025). “Device and Method for Converting Prompt for Generating Image”. *KR Patent 10-2844089* (`Registered`; App. 10-2023-0045807). — [KIPRIS](https://doi.org/10.8080/1020230045807)
- Joy Song, Jeonghwan Lee, Sooyeon Park, Hyewon Yoon, and **Hyuntak Kim** (2025). “Device and Method for Generating Prompt in order for Image Generation”. *KR Patent 10-2828619* (`Registered`; App. 10-2023-0002678). — [KIPRIS](https://doi.org/10.8080/1020230002678)
