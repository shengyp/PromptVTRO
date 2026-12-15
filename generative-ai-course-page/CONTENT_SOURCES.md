# 课程内容依据

本页的课程名称、基本信息、八个教学单元顺序、每单元学时、考核比例与教材书目来自用户提供的《重庆人工智能学院课程教学大纲_盛泳潘_2026.08.10.docx》。课程介绍和每个单元的详细说明由该大纲的“课程简介”“课程目标”“教学内容及要求”归纳，再结合下表公开研究论文与官方教程扩写。右栏阅读由页面编写者推荐，并非学习通课件或教师指定阅读。“先读”“选读”只是建议顺序；长篇论文可先看摘要、导论和方法图。

课程团队的盛泳潘、邓婉婷、钟寒雪头像由用户提供。教学安排中“相关开放工程”由页面编写者按章节主题选取，均指向项目的公开 GitHub 仓库，并非教学大纲指定的实验项目；项目链接和用途说明见页面及 `scripts/build_site.py` 中的 `projects` 列表。

| 单元 | 扩写时参考的公开研究资料 |
| --- | --- |
| 1 初识大语言模型 | 先读：[Hugging Face LLM 课程导论](https://huggingface.co/learn/llm-course/en/chapter1/1)；选读：[On the Opportunities and Risks of Foundation Models](https://arxiv.org/abs/2108.07258)（建议读摘要与导论） |
| 2 大语言模型基础 | 先读：[Hugging Face Transformer 讲解（中文）](https://huggingface.co/learn/llm-course/zh-CN/chapter1/4)；选读：[Attention Is All You Need](https://arxiv.org/abs/1706.03762)、[Improving Language Understanding by Generative Pre-Training](https://cdn.openai.com/research-covers/language-unsupervised/language_understanding_paper.pdf) |
| 3 指令微调 | 先读：[Finetuned Language Models Are Zero-Shot Learners（FLAN）](https://arxiv.org/abs/2109.01652)、[LoRA: Low-Rank Adaptation of Large Language Models](https://arxiv.org/abs/2106.09685)；选读：[Training language models to follow instructions with human feedback](https://arxiv.org/abs/2203.02155)（人类反馈部分） |
| 4 提示设计与上下文学习 | 先读：[Language Models are Few-Shot Learners](https://arxiv.org/abs/2005.14165)；选读：[Large Language Models Are Human-Level Prompt Engineers](https://arxiv.org/abs/2211.01910) |
| 5 思维链提示 | 先读：[Chain-of-Thought Prompting Elicits Reasoning in Large Language Models](https://arxiv.org/abs/2201.11903)；选读：[Self-Consistency Improves Chain of Thought Reasoning in Language Models](https://arxiv.org/abs/2203.11171) |
| 6 检索增强生成 | 先读：[Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401)；选读：[Dense Passage Retrieval for Open-Domain Question Answering](https://arxiv.org/abs/2004.04906)（检索组件） |
| 7 大语言模型评估 | 先读：[Holistic Evaluation of Language Models](https://arxiv.org/abs/2211.09110)；选读：[TruthfulQA: Measuring How Models Mimic Human Falsehoods](https://arxiv.org/abs/2109.07958)（真实性评价案例） |
| 8 典型应用场景 | 先读：[LaMDA: Language Models for Dialog Applications](https://arxiv.org/abs/2201.08239)（对话）；选读：[InstructUIE](https://arxiv.org/abs/2304.08085)（信息抽取）、[Evaluating Large Language Models Trained on Code](https://arxiv.org/abs/2107.03374)（代码生成）。内容创作的基础能力已在第 4 单元的 GPT-3 阅读中涉及。 |

课程介绍已压缩为两段：第一段解释模型能力、提示设计、检索与可靠性之间的关系，第二段概述教学路径与学习目标。写作时参考了基础模型报告、GPT-3、RAG 与 HELM 的原始论文。斯坦福 CS329Z 页面仅作为信息编排参考；课表按“主题、说明、材料与阅读”组织。斯坦福原课程的教学内容、作业、日期、课件和视频未移植。
