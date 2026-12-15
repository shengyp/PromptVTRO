from html import escape
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
lessons = [
    (
        "初识大语言模型",
        "认识生成式人工智能、大语言模型与基础模型的关系。沿着数据准备、预训练、适配与推理的流程，梳理模型为何能完成问答、写作等任务，同时认识事实错误、知识时效性与使用成本等边界；了解常见开源代码与模型资源的作用。",
        [
            ("Hugging Face：LLM 课程导论（英文）", "https://huggingface.co/learn/llm-course/en/chapter1/1", "先读"),
            ("基础模型报告（建议读摘要与导论）", "https://arxiv.org/abs/2108.07258", "选读"),
        ],
    ),
    (
        "大语言模型基础",
        "从词元表示、自注意力和位置编码理解 Transformer 的核心思路，再看 GPT 如何利用已有文本逐步预测下一个词元。结合上下文长度和生成策略，解释输入内容及推理设置为何会影响输出，并建立阅读模型结构图的基本能力。",
        [
            ("Hugging Face：Transformer 如何工作（中文）", "https://huggingface.co/learn/llm-course/zh-CN/chapter1/4", "先读"),
            ("Transformer 原论文", "https://arxiv.org/abs/1706.03762", "选读"),
            ("GPT 原论文", "https://cdn.openai.com/research-covers/language-unsupervised/language_understanding_paper.pdf", "选读"),
        ],
    ),
    (
        "指令微调",
        "区分预训练、监督式指令微调与基于人类反馈的进一步优化。学习如何把任务、输入和期望输出组织成指令数据，讨论数据质量对模型行为的影响；对比全量微调与 LoRA，理解参数高效微调如何降低训练所需的可更新参数量。",
        [
            ("FLAN：指令微调", "https://arxiv.org/abs/2109.01652", "先读"),
            ("LoRA：参数高效微调", "https://arxiv.org/abs/2106.09685", "先读"),
            ("InstructGPT：人类反馈", "https://arxiv.org/abs/2203.02155", "选读"),
        ],
    ),
    (
        "提示学习：提示设计与上下文学习",
        "把任务目标、必要背景、限制条件和输出格式写成清晰提示，并用少量示例展示期望结果。比较零样本与少样本提示，观察示例选择、顺序和表达方式对结果的影响；依据一组任务样例迭代提示，学习自动化提示优化的基本思想。",
        [
            ("GPT-3：上下文学习", "https://arxiv.org/abs/2005.14165", "先读"),
            ("APE：自动提示优化", "https://arxiv.org/abs/2211.01910", "选读"),
        ],
    ),
    (
        "提示学习：思维链提示",
        "针对需要多步推理的任务，学习用示例引导模型呈现中间步骤，并比较直接回答与分步求解的效果。了解自一致性等增强方法：生成多条推理路径，再比较最终答案；同时检查推理步骤和结论，避免把看似完整的解释直接当成正确证明。",
        [
            ("思维链提示原论文", "https://arxiv.org/abs/2201.11903", "先读"),
            ("自一致性方法", "https://arxiv.org/abs/2203.11171", "选读"),
        ],
    ),
    (
        "提示学习：检索增强生成",
        "理解检索增强生成如何把外部资料与模型生成结合起来。按资料分段、建立索引、检索相关片段、组织证据和生成回答的顺序梳理流程；分析检索不到、检索不准或证据被误用时的错误，并练习核对回答与资料来源是否一致。",
        [
            ("RAG 原论文", "https://arxiv.org/abs/2005.11401", "先读"),
            ("DPR：稠密段落检索", "https://arxiv.org/abs/2004.04906", "选读"),
        ],
    ),
    (
        "大语言模型评估",
        "先确定使用场景、任务样本和可比较的基线，再选择与目标相符的评价方法。除任务正确性外，关注事实可靠性、鲁棒性、公平性和效率等维度；比较自动指标与人工复核的作用，理解为什么单个演示样例不能代表模型在真实任务中的表现。",
        [
            ("HELM：综合评估框架", "https://arxiv.org/abs/2211.09110", "先读"),
            ("TruthfulQA：真实性评估案例", "https://arxiv.org/abs/2109.07958", "选读"),
        ],
    ),
    (
        "大语言模型典型应用场景",
        "结合内容创作、对话系统、信息抽取与知识图谱、代码生成与编程辅助等场景，分析输入、输出、所需知识和质量检查方式。认识本地部署与代码调试的基本环节，并比较不同任务对准确性、隐私、成本和人工审核的要求。",
        [
            ("LaMDA：对话系统案例", "https://arxiv.org/abs/2201.08239", "先读"),
            ("InstructUIE：信息抽取案例", "https://arxiv.org/abs/2304.08085", "选读"),
            ("Codex：代码生成案例", "https://arxiv.org/abs/2107.03374", "选读"),
        ],
    ),
]
books = [
    "《大语言模型》，赵鑫、李军毅、周昆、唐天一、文继荣，高等教育出版社，2024 年 12 月。",
    "《大语言模型：基础与前沿》，熊涛，人民邮电出版社，2024 年 4 月。",
    "《大语言模型：原理、应用与优化》，苏之阳、王锦鹏、姜迪、宋元峰，机械工业出版社，2024 年 10 月。",
    "《自然语言处理与大语言模型原理详解》，杨灵玑，清华大学出版社，2025 年 8 月。",
    "《图解大模型：生成式 AI 原理与实战》，Jay Alammar、Maarten Grootendorst，人民邮电出版社，2025 年 5 月。",
    "《大模型轻量化：模型压缩与训练加速》，梁志远，清华大学出版社，2025 年 4 月。",
]

# 每讲对应的公开工程。与 lessons 顺序保持一致。
projects = [
    [("Transformers", "https://github.com/huggingface/transformers", "模型加载与推理")],
    [("nanoGPT", "https://github.com/karpathy/nanoGPT", "GPT 结构与训练")],
    [("PEFT", "https://github.com/huggingface/peft", "LoRA 微调"), ("TRL", "https://github.com/huggingface/trl", "指令微调与对齐")],
    [("DSPy", "https://github.com/stanfordnlp/dspy", "提示与示例优化")],
    [("LLM Reasoners", "https://github.com/maitrix-org/llm-reasoners", "推理策略实现")],
    [("LangChain", "https://github.com/langchain-ai/langchain", "检索增强应用"), ("LlamaIndex", "https://github.com/run-llama/llama_index", "文档索引与检索")],
    [("LM Evaluation Harness", "https://github.com/EleutherAI/lm-evaluation-harness", "模型基准评估"), ("promptfoo", "https://github.com/promptfoo/promptfoo", "提示与应用测试")],
    [("Ollama", "https://github.com/ollama/ollama", "本地运行模型"), ("Open WebUI", "https://github.com/open-webui/open-webui", "对话应用界面")],
]

def reading_html(readings):
    links = "".join(
        f'<li><span class="reading-kind">{escape(kind)}</span><a href="{escape(url, quote=True)}" target="_blank" rel="noopener noreferrer">{escape(label)}</a></li>'
        for label, url, kind in readings
    )
    return f'<div class="lesson-readings"><strong>参考阅读：</strong><ul>{links}</ul></div>'


def projects_html(items):
    links = "".join(
        f'<li><a href="{escape(url, quote=True)}" target="_blank" rel="noopener noreferrer">{escape(label)}</a><span class="project-brief">{escape(description)}</span></li>'
        for label, url, description in items
    )
    return f'<div class="lesson-projects"><ul>{links}</ul></div>'


lesson_rows = "\n".join(
    f'<tr class="{"alt" if i % 2 == 0 else ""}"><td>{i}</td><td>2</td>'
    f'<td><span class="lec-title">{escape(title)}</span><span class="lec-desc">{escape(summary)}</span>'
    '<div class="lesson-materials" aria-label="本讲课件与视频位置">'
    '<span class="media-placeholder" title="PPT 尚未提供" aria-label="PPT 尚未提供">↓ PPT</span>'
    '<span class="media-placeholder" title="视频尚未提供" aria-label="视频尚未提供">▶ 视频</span>'
    '</div></td>'
    f'<td>{reading_html(readings)}</td><td>{projects_html(projects[i - 1])}</td></tr>'
    for i, (title, summary, readings) in enumerate(lessons, 1)
)
book_items = "\n".join(f"<li>{escape(book)}</li>" for book in books)

page = '''<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>生成式人工智能：提示工程基础 · 课程页面</title>
  <meta name="description" content="生成式人工智能：提示工程基础课程页面。依据用户提供的教学大纲展示课程信息、八个教学单元与考核方式。">
  <link rel="icon" type="image/png" href="static/images/swu-seal.png">
  <link rel="stylesheet" href="static/css/main.css">
  <link rel="stylesheet" href="static/css/generative.css">
</head>
<body>
  <nav class="navbar navbar-default navbar-fixed-top" aria-label="课程导航">
    <div class="container">
      <div class="navbar-header">
        <a class="navbar-brand" href="#top">生成式人工智能</a>
        <button class="navbar-toggle" type="button" aria-controls="nav-menu" aria-expanded="false" aria-label="打开导航菜单">
          <span class="icon-bar"></span><span class="icon-bar"></span><span class="icon-bar"></span>
        </button>
      </div>
      <div class="navbar-collapse" id="nav-menu">
        <ul class="nav navbar-nav navbar-right">
          <li><a href="#overview">课程介绍</a></li>
          <li><a href="#schedule">教学安排</a></li>
          <li><a href="#assessment">考核与时间</a></li>
          <li><a href="#references">教材资源</a></li>
        </ul>
      </div>
    </div>
  </nav>

  <main id="top">
    <header id="header" class="demo-header">
      <div class="institution-logos" aria-label="院校标识展示">
        <a href="https://www.swu.edu.cn/" target="_blank" rel="noopener noreferrer"><img src="static/images/swu-seal.png" alt="西南大学校徽"><span>西南大学</span></a>
        <a href="https://www.cqcai.edu.cn/" target="_blank" rel="noopener noreferrer"><img src="static/images/cqcai-seal.png" alt="重庆人工智能学院标识"><span>重庆人工智能学院</span></a>
        <a href="https://www.cqupt.edu.cn/" target="_blank" rel="noopener noreferrer"><img src="static/images/cqupt.png" alt="重庆邮电大学标识"><span>重庆邮电大学</span></a>
      </div>
      <h1>生成式人工智能</h1>
      <h3>提示工程基础</h3>
      <p class="english-title">Generative Artificial Intelligence: Foundations of Prompt Engineering</p>
    </header>

    <section class="container sec" id="course-info" aria-labelledby="course-info-title">
      <h2 id="course-info-title">课程信息</h2>
      <div class="course-facts">
        <div><span>课程编号</span><strong>B010307</strong></div>
        <div><span>课程负责人</span><strong>盛泳潘</strong></div>
        <div><span>总学时</span><strong>16 学时</strong></div>
        <div><span>学分</span><strong>1 学分</strong></div>
      </div>
      <p class="course-detail">理论 8 学时 · 实验 8 学时 · 适用专业：不限专业 · 先修课程：深度学习、自然语言处理</p>
      <div class="course-team" aria-labelledby="course-team-title">
        <h3 id="course-team-title">课程团队</h3>
        <div class="team-members">
          <figure class="team-member team-member-sheng"><img src="static/images/sheng-yongpan.jpg" alt="盛泳潘头像" width="112" height="112" loading="lazy"><figcaption>盛泳潘</figcaption></figure>
          <figure class="team-member team-member-deng"><img src="static/images/deng-wanting.png" alt="邓婉婷头像" width="112" height="112" loading="lazy"><figcaption>邓婉婷</figcaption></figure>
          <figure class="team-member team-member-zhong"><img src="static/images/zhong-hanxue.jpg" alt="钟寒雪头像" width="112" height="112" loading="lazy"><figcaption>钟寒雪</figcaption></figure>
        </div>
      </div>
    </section>

    <section class="container sec sechighlight" id="overview" aria-labelledby="overview-title">
      <h2 id="overview-title">课程介绍</h2>
      <p>以大语言模型为代表的生成式人工智能，依靠大规模预训练形成可迁移的语言能力。GPT 类模型根据上下文逐步预测后续词元；通过说明任务、提供示例、补充背景并约束输出，同一模型可处理问答、写作、信息抽取和编程。提示工程关注如何组织这些信息，让模型按任务要求工作，并用任务样例检验效果。对于专业或新近知识，检索增强生成可引入外部资料，使回答有据可查。但流畅的文字不等于可靠的结论：训练数据偏差、提示变化和检索失误都可能影响结果，需要同时考察正确性、稳定性与信息来源。</p>
      <p>课程沿着这一问题链条，先理解 Transformer 与 GPT 的基本原理，以及指令微调、LoRA 如何调整模型行为；再学习上下文学习、思维链提示和检索增强生成，比较它们对不同任务的作用。学生将围绕内容创作、问答、信息抽取与代码辅助等场景，设计提示、选择资料、设置评价标准并检查模型输出，逐步形成从任务表述到证据核查和效果评估的工作方法，同时遵守知识产权、学术诚信和负责任使用人工智能的要求。</p>
      <div class="overview-sources">相关研究：<a href="https://arxiv.org/abs/2108.07258" target="_blank" rel="noopener noreferrer">基础模型报告</a> · <a href="https://arxiv.org/abs/2005.14165" target="_blank" rel="noopener noreferrer">GPT-3 论文</a> · <a href="https://arxiv.org/abs/2005.11401" target="_blank" rel="noopener noreferrer">RAG 论文</a> · <a href="https://arxiv.org/abs/2211.09110" target="_blank" rel="noopener noreferrer">HELM 评估</a></div>
    </section>

    <section class="container sec" id="schedule" aria-labelledby="schedule-title">
      <h2 id="schedule-title">教学安排</h2>
      <p class="section-note">8 个教学单元及每单元 2 学时来自教学大纲。右侧阅读资料和开放工程由页面编写者依据公开论文、官方教程及项目仓库推荐，非教师指定内容；“先读”“选读”仅表示建议顺序，长篇论文可先看摘要与方法图。学习通课件尚未核对，每讲下方保留 PPT 与视频位置。</p>
      <div class="table-wrap">
        <table class="table course-table">
          <colgroup><col class="col-number"><col class="col-hours"><col class="col-lesson"><col class="col-reading"><col class="col-project"></colgroup>
          <thead><tr class="active"><th scope="col">序次</th><th scope="col">学时</th><th scope="col">讲座</th><th scope="col">课程资料</th><th scope="col">相关开放工程</th></tr></thead>
          <tbody>
__LESSONS__
          </tbody>
        </table>
      </div>
    </section>

    <section class="container sec sechighlight" id="assessment" aria-labelledby="assessment-title">
      <h2 id="assessment-title">考核与时间</h2>
      <p>总评成绩由过程性考核（40%）和期末考核（60%）组成。</p>
      <table class="table assessment-table">
        <thead><tr class="active"><th scope="col">考核项目</th><th scope="col">内容</th><th scope="col">占比</th><th scope="col">截止日期</th></tr></thead>
        <tbody>
          <tr><td>过程性考核</td><td>到课情况与课后作业（2 次）</td><td>40%</td><td>&nbsp;</td></tr>
          <tr class="alt"><td>期末考核</td><td>课程报告，共 10 题：8 道理论题、2 道编程题</td><td>60%</td><td>&nbsp;</td></tr>
        </tbody>
      </table>
      <p class="section-note">具体上课时间、地点与提交日期尚未提供。</p>
    </section>

    <section class="container sec" id="references" aria-labelledby="references-title">
      <h2 id="references-title">教材与教学资源</h2>
      <p class="section-note">下列书目来自教学大纲；课程专用讲义、PPT 与视频见上方教学安排，未提供的入口留空。</p>
      <ol class="book-list">
__BOOKS__
      </ol>
    </section>
  </main>

  <footer class="demo-footer"><div class="container">页面结构参考 <a href="https://cs329z.stanford.edu/index.html" target="_blank" rel="noopener noreferrer">Stanford CS329Z</a>；课程资料依据用户提供的 2026 年 8 月教学大纲整理。本页面为预览，院校标识用于版式展示，不代表院校正式发布或联合开课。</div></footer>

  <script>
    const toggle = document.querySelector('.navbar-toggle');
    const menu = document.querySelector('#nav-menu');
    toggle.addEventListener('click', () => {
      const open = menu.classList.toggle('in');
      toggle.setAttribute('aria-expanded', String(open));
      toggle.setAttribute('aria-label', open ? '关闭导航菜单' : '打开导航菜单');
    });
    menu.querySelectorAll('a').forEach(link => link.addEventListener('click', () => {
      menu.classList.remove('in');
      toggle.setAttribute('aria-expanded', 'false');
    }));
  </script>
</body>
</html>
'''

page = page.replace("__LESSONS__", lesson_rows).replace("__BOOKS__", book_items)
(ROOT / "dist" / "index.html").write_text(page, encoding="utf-8")
