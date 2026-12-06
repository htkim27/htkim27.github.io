---
title: Profile
description: AI Research Engineer 김현탁의 경력, 연구, 그리고 제품 개발 경험입니다.
tags:
  - career
---
# 김현탁 · AI Research Engineer

[gusxkr1126@gmail.com](mailto:gusxkr1126@gmail.com) · [GitHub](https://github.com/htkim27) · [LinkedIn](https://www.linkedin.com/in/hyuntak-kim-7b633b2aa) · [Blog](https://htkim27.github.io/) · Seoul, South Korea

---
## Experience

### CJ Group · AI Engineer
*2024.03 — Present* · Seoul, South Korea
- 글로벌 라이프스타일 기업 CJ의 지주사 소속 인하우스 AI 조직 ('25 기준 약 40명 규모, 그룹 연매출 45조원)
- 엔터테인먼트 부문 계열사(CJ ENM, Studio Dragon) AX를 위한 LLM·Agent 기술 연구·개발 전반 진행

#### 1. SCRIPTo — 작가·PD 대본 창작 지원 Agent 솔루션 (CJ ENM, Studio Dragon)
- **성과**: '26 현업 PD **14명** 실사용 배포, 솔루션 활용 대본 **2건** 실제 편성 심사 진행 중
- **역할**: 에이전트 코어·평가 체계 구축 및 베타 서비스 배포·운영
	- 작가·PD 워크플로우에 기반한 **Assistant 스타일 협업 창작 UX 데모** 제안 및 구현, 핵심 제품 방향으로 채택
	- 커스텀 **Agent Harness** 설계 및 대본 창작 도구·현업 노하우를 모듈형 **Skill**로 이식
	- 자동 평가 파이프라인 및 팀 공용 **Evaluator Console** 구축, 모델·하네스 업데이트 전 회귀 검증 체계화 ([W1](https://htkim27.github.io/post/eval-driven-agent-development))
	- AWS·온프레미스 서버 배포, **운영 모니터링 대시보드** 구축 및 실사용 버그 대응 총괄

#### 2. SCRIPTy — 드라마 투자 결정 대본 분석 AI 서비스 (CJ ENM)
- **성과**: '25·'26 누적 **100건 이상** 심사 대본 실무 분석 적용, 핵심 아키텍처 **ACL 2025 Main Track** 게재 ([P1](https://aclanthology.org/2025.acl-long.500/))
- **역할**: 초장문 대본(>10K 토큰) 투자 평가를 위한 서사 특화 **Context Engineering** 연구·개발
	- **Context Engineering**: 오픈소스 LLM(Llama, Cohere)의 **Context Rot** 해소를 위한 서사 특화 **Context Summarization** 연구
	- **멀티 LLM 워크플로우**: 대본 요약·핵심 특징(사건·인물 관계) 추출 → 내부 투자 기준별 근거 분석·스코어링으로 이어지는 계층형 평가 파이프라인 개발 (LangGraph)

- **연구·IP 성과**: **ACL 2025 Main Track** 제1저자(공동) 논문 게재 및 콘텐츠 AI 핵심 알고리즘 국내·미국 특허 **8건 출원(1건 등록)**

---

### OnomaAI · AI팀 리드, 사내 이사
*2022.07 — 2024.02* · Seoul, South Korea
- 생성형 AI 기반 콘텐츠 솔루션 스타트업 ('24 기준 약 11명 규모, Pre-A 누적 투자 약 10억 · TIPS 선정)
- AI 솔루션 연구·개발 총괄, 투자 유치 및 대외 홍보를 위한 기술 IR·프리세일즈 PT 진행

#### [TooToon](https://tootoon.ai/ko) — 웹툰 기획안 및 밑그림 생성 솔루션
- **성과**: **CES 2024 혁신상** 수상 ([기사](https://www.sisajournal.com/news/articleView.html?idxno=276769)), 개인 작가·웹툰 제작사(B2B) 실무 도입
- **역할**: 텍스트·이미지 생성 모델 학습부터 추론 서빙 백엔드까지 핵심 AI 기능 End-to-End 구현
	- **기획·시놉시스 생성**: **Llama 2** 기반 웹툰 스토리텔링 특화 sLLM 파인튜닝 및 학습 데이터 파이프라인 구축
	- **프롬프트 자동 추출**: 자연어 지문을 이미지 프롬프트로 변환하는 **KoBERT** 기반 품사·NER 파이프라인 구축
	- **작가 개인화**: 비개발자 작가가 직접 캐릭터를 학습하는 노코딩 **Stable Diffusion LoRA** 플랫폼 구축
	- **멀티 모델 서빙**: **FastAPI** 기반 텍스트·이미지 멀티 모델 추론 서빙 백엔드 설계 및 프로덕션 배포

- **연구·IP 성과**: 이미지 프롬프트·생성 파이프라인 관련 국내 특허 **3건 등록** 및 **IEEE BigComp 2023** 논문 게재 ([P2](https://ieeexplore.ieee.org/document/10066714))

---
## Education

- **연세대학교 인공지능융합대학** · 디지털애널리틱스융합전공 석사 | *2022.03 — 2024.02*
  - 석사 학위논문: *한국어 시놉시스 생성 모델 학습 및 인스트럭션 튜닝* — [dCollection](https://dcollection.yonsei.ac.kr/srch/srchDetail/000000552620)
- **연세대학교 상경대학** · 경제학 학사 (역사학 복수전공) | *2016.03 — 2022.02*

---
## Projects & Writing

### Projects
- **[RoboSpine](https://github.com/htkim27/robospine) — 프론티어 모델 기반 Robot-Use Harness 리서치 & 프레임워크** | *2026.11 — Present*
  - Training-free 장기 태스크 로봇 제어를 위한 20+편의 최신 하네스 논문·시스템을 원문 검증·축별(action·memory·verify·safety·cost) 아카이빙하고, 근거 기반의 경량 코어·플러그인 아키텍처 설계 중
- **[Trend Monitor](https://github.com/htkim27/trend-monitor) — 로보틱스·AI 에이전트 일일 트렌드 자동 브리핑 시스템** | *2026.11 — Present*
  - arXiv·빅테크·오픈소스 등 36개 소스를 매일 자동 수집해 '사건(Event)' 단위로 통합하고, 7일 평균 대비 급증 토픽 랭킹 및 웹·Google Workspace 발행까지 무인 운영하는 경량 파이프라인 구축
- **[Omni-IoT](https://github.com/htkim27/omni-iot) — 로컬 PC 기반 오프라인 음성 제어 AI 에이전트** | *2026.09*
  - 16GB VRAM 로컬 환경에서 `llama.cpp` GPU 레이어 오프로딩과 LLM–TTS 실시간 스트리밍 파이프라인을 설계해 음성 응답 지연을 **8~12초 → 2.68초대**로 단축 ([W2](https://htkim27.github.io/post/omni-iot_v2v-latency-optimization))

### Writing
- **[W1]** **[AI 에이전트 평가 시스템 구축기: 크게 시작해 실패하고, 작게 쌓으며 배운 것](https://htkim27.github.io/post/eval-driven-agent-development)** | *2026.09*
  - 에이전트 실무 평가의 실패 원인을 회고하고, Git 커밋 단위 런타임 비교 및 트랜스크립트·채점 근거를 시각화하는 평가 콘솔 기반의 평가 주도 개발(Eval-Driven Development) 체계 정리
- **[W2]** **[방구석 PC로 자비스 만들기: 답답했던 대화 딜레이 해결하기](https://htkim27.github.io/post/omni-iot_v2v-latency-optimization)** | *2026.09*
  - 로컬 음성 에이전트의 End-to-End 지연 구간을 프로파일링하고, GPU 레이어 오프로딩 및 문장 단위 스트리밍 TTS 파이프라인으로 체감 응답 속도를 개선한 기록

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
