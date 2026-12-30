# 🔬 ResearchForge AI

### Multi-Agent AI Research & Report Generation System

ResearchForge AI is a multi-agent research assistant that autonomously investigates a given topic, evaluates the quality of the collected research, performs analytical synthesis, and generates a structured evidence-based report.

The system uses specialized AI agents rather than relying on a single LLM call. Each agent has a dedicated responsibility in the research pipeline, enabling the system to separate information retrieval, quality evaluation, analytical reasoning, and report generation.

---

## ✨ Key Features

* 🔍 **Automated Web Research** using search tools and LLM-powered research agents
* 🤖 **Multi-Agent Architecture** with specialized agents for different stages
* 🧪 **Research Quality Evaluation** using a dedicated evaluator agent
* 🔄 **Iterative Research Loop** that repeats research when quality is below the required threshold
* 📊 **Data Analysis** for identifying trends, patterns, comparisons, relationships, and anomalies
* ✍️ **AI Report Generation** that synthesizes research and analysis into a professional report
* 📚 **Source & Evidence Awareness** with emphasis on credible and recent information
* ⚠️ **Uncertainty Handling** for conflicting, incomplete, or insufficient evidence
* 📄 **Markdown and PDF downloads**
* 📊 **Live progress** with research scores, attempts and citation coverage
* 🖥️ **Streamlit Web Interface**

---

# 🧠 System Architecture

```text
Topic + depth → Serper search → Research Specialist → Quality Evaluator
                                      ↑                      │
                                      └── Retry with feedback┤
                                                             ↓
                                     Selected findings → Data Analyst
                                                             ↓
                                         Final report ← Content Writer
```

The first passing attempt goes to the analyst. If all three attempts fail, the app uses the highest-scoring findings and labels the report as a draft.

---

# 🤖 AI Agents

The system contains four specialized agents.

## 🔍 Research Specialist

Responsible for:

* Understanding the research topic
* Breaking the topic into research areas
* Searching multiple sources
* Gathering relevant facts and statistics
* Identifying recent developments
* Comparing different perspectives
* Identifying uncertainties and limitations
* Organizing evidence for downstream agents

---

## 🧪 Research Quality Evaluator

Acts as a research-quality auditor.

It evaluates the research across multiple dimensions:

| Dimension                   | Weight |
| --------------------------- | -----: |
| Relevance                   |    10% |
| Completeness                |    15% |
| Source Quality              |    15% |
| Source Diversity            |    10% |
| Evidence / Citation Support |    15% |
| Source Recency              |    10% |
| Fact / Opinion Separation   |     5% |
| Uncertainty Handling        |     5% |
| Structural Quality          |     5% |
| Analytical Value            |    10% |

### How research is selected

Pydantic validates ten scores from 0 to 10. Python applies the weights above to calculate the research score out of 100. An attempt passes when all four checks succeed.

- The score is at least 80/100.
- The evaluator returns `PASS`.
- The findings cite at least one source returned by Serper.
- The citation check finds no unknown source IDs.

Each retry receives the previous findings and the evaluator's feedback.

### Depth and sources

| Depth | Target sources | Target words |
|---|---:|---:|
| Basic | 3 | 400 |
| Intermediate | 5 | 800 |
| Detailed | 8 | 1500 |

These are targets. The app assigns IDs to Serper results and checks final references against search results available to the selected attempt. Coverage measures text lines with recognized IDs, excluding headings. Review the original evidence before relying on a claim.

## 📊 Data Analyst

Transforms research findings into analytical insights.

The analyst examines:

* Patterns
* Trends
* Relationships
* Comparisons
* Numerical data
* Significant differences
* Anomalies
* Implications
* Research limitations
* Evidence-supported conclusions

The goal is to answer:

> **What does the research actually tell us?**

rather than simply summarizing the research.

---

## ✍️ Content Writer

The writer combines research and analysis. The app then appends the source links.

The report includes:

* Executive Summary
* Introduction
* Main Findings
* Analysis & Insights
* Trends & Developments
* Challenges & Risks
* Opportunities
* Limitations & Uncertainties
* Conclusions
* Recommendations
* Sources & References

---

## Sources and references

The app adds links to the end of the report. Search results that the writer did not cite appear under a separate heading. If the search returns no sources, the report says so.

---

# 🛠️ Technology Stack

## AI / LLM

* Python
* CrewAI
* Pydantic for validating evaluation results
* Google Gemini API

## Research

* Serper API
* CrewAI Tools

## Application

* Streamlit

## Configuration

* python-dotenv

## Output

* Markdown
* PDF export with ReportLab

---

# 📁 Project Structure

```text
researchcrew-ai/
│
├── agents/
│   ├── content_writer.py
│   ├── data_analyst.py
│   ├── research_agent.py
│   └── research_evaluator.py
│
├── tasks/
│   ├── analysis_task.py
│   ├── research_quality_task.py
│   ├── research_task.py
│   └── writing_task.py
│
├── app.py
├── crew.py
├── requirements.txt
├── model.py
├── .gitignore
│
├── reports.py
└── test_research.py
```

---

# 🚀 Getting Started

## 1. Clone the Repository

```bash
git clone https://github.com/msangeeth28/researchcrew-ai.git
cd researchcrew-ai
```

---

## 2. Create a Virtual Environment

### Windows

```bash
py -3.12 -m venv venv
venv\Scripts\activate
```

### macOS / Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Configure Environment Variables

Create a `.env` file in the project folder. Add your Serper key, your Google Gemini API key and a Gemini model available to your account. All four agents use the same model.

```env
SERPER_API_KEY=your_serper_api_key
GOOGLE_API_KEY=your_google_api_key
GEMINI_MODEL=gemini-3.1-flash-lite
```

> **Important:** Never commit your `.env` file to GitHub.
---

# ▶️ Run the Application

Start the Streamlit application:

```bash
streamlit run app.py
```

The application will open in your browser.

Enter a research topic such as:

```text
AI Agents in Healthcare
```

or:

```text
Impact of Generative AI on Software Development
```

Then click:

```text
Start research
```

---

# 📄 Generated Outputs

Reports stay in your Streamlit session. Download the selected research, quality evaluation and analysis as Markdown. The final report is available in both Markdown and PDF.

Run `python -m unittest -q` to test the workflow with simulated responses.

# 💡 Example Workflow

### Input

```text
Artificial Intelligence in Education
```

The system performs:

```text
1. Understand research topic
          ↓
2. Search multiple sources
          ↓
3. Gather facts and statistics
          ↓
4. Evaluate research quality
          ↓
5. Repeat research if quality is insufficient
          ↓
6. Analyze trends and relationships
          ↓
7. Identify implications and limitations
          ↓
8. Generate final professional report
```

---

# 🎯 Design Goals

ResearchForge AI was designed around four principles:

## 1. Specialization

Different agents perform different responsibilities instead of asking a single model to perform the entire workflow.

## 2. Evidence Awareness

Important claims should be connected to reliable sources whenever possible.

## 3. Quality Control

Research is evaluated before being passed to downstream analytical and writing stages.

## 4. Separation of Responsibilities

```text
Research Agent
      ↓
Evidence
      ↓
Quality Evaluator
      ↓
Reliability
      ↓
Data Analyst
      ↓
Meaning
      ↓
Content Writer
      ↓
Communication
```

---

# ⚠️ Limitations

This system is an AI-assisted research tool and should not be treated as an authoritative source of truth.

Potential limitations include:

* LLM-generated reasoning can contain errors.
* Search results may contain unreliable information.
* Source quality assessment is partly model-driven.
* A recognized citation does not prove the claim is true.
* Different sources may use different definitions or methodologies.
* Rapidly changing topics may require additional manual verification.
* Generated recommendations should be reviewed by a human before being used for important decisions.

The system therefore emphasizes evidence, source diversity, uncertainty handling, and explicit limitations rather than assuming that every generated statement is correct.

---

# 🔮 Future Improvements

Planned improvements include:

* Claim-to-source verification
* Source credibility scoring
* Persistent research history
* Vector database / semantic retrieval
* Research comparison across multiple runs
* Agent execution monitoring and observability
* Automated evaluation benchmarks
* Authentication and multi-user support

---

# 📊 Future Evaluation Experiment

A major future direction is evaluating whether iterative research improves report quality.

Three configurations can be compared:

### A. Single LLM

```text
Single LLM
    ↓
Final Report
```

### B. Multi-Agent Pipeline

```text
Research
    ↓
Analysis
    ↓
Writing
```

### C. Quality-Controlled Pipeline

```text
Research
    ↓
Evaluation
    ↓
Retry
    ↓
Analysis
    ↓
Writing
```

### Possible Evaluation Metrics

* Factual accuracy
* Citation coverage
* Source diversity
* Research completeness
* Human-rated report quality
* Unsupported claim rate
* Research iteration count

This would allow the effectiveness of the iterative multi-agent architecture to be measured rather than assumed.

---

# 🎓 Project Motivation

Researching a topic manually often requires searching multiple sources, comparing information, identifying important evidence, analyzing findings, and finally organizing everything into a readable report.

ResearchForge AI explores whether these stages can be decomposed into specialized AI agents and connected through an automated workflow with quality evaluation.

The project was built as an exploration of:

* Agentic AI
* LLM orchestration
* Automated research
* Evidence-aware synthesis
* AI-assisted report generation

---

# 👨‍💻 Author

**P T M SANGEETH**

B.Tech — AI and Data Science

### Interested in:

* Artificial Intelligence
* Generative AI
* Multi-Agent Systems
* Machine Learning
* LLM Applications

---

# ⭐ If you find this project interesting

Feel free to explore the architecture, experiment with different research topics, and improve the evaluation and verification pipeline.
