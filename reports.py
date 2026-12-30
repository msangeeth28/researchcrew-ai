import re
from io import BytesIO
from typing import Annotated, Literal
from urllib.parse import urlsplit
from xml.sax.saxutils import escape

from pydantic import BaseModel, Field
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph


# Source and word counts are targets for the agents.
DEPTHS = {
    "Basic": (3, 400, "Summarize the main facts briefly."),
    "Intermediate": (5, 800, "Compare findings and discuss limitations."),
    "Detailed": (8, 1500, "Compare perspectives, statistics and trends in depth."),
}

# The order matches the ten questions in research_quality_task.py.
WEIGHTS = {
    "Relevance": 10, "Completeness": 15, "Source quality": 15,
    "Source diversity": 10, "Citations": 15, "Recency": 10,
    "Fact vs opinion": 5, "Uncertainty": 5, "Structure": 5, "Analysis": 10
}


class Evaluation(BaseModel):
    scores: list[Annotated[int, Field(ge=0, le=10)]] = Field(min_length=10, max_length=10)
    decision: Literal["PASS", "REVIEW", "FAIL"]
    issues: list[str]
    improvements: list[str]

    @property
    def score(self):
        # Python calculates the total so the model only grades each dimension.
        total = sum(mark * weight for mark, weight in zip(self.scores, WEIGHTS.values()))
        return total / 10

    def markdown(self):
        lines = [f"## Score: {self.score}/100 · {self.decision}", ""]
        for name, mark in zip(WEIGHTS, self.scores):
            lines.append(f"- {name}: {mark}/10")
        lines.extend(["", "### Issues", *self.issues, "", "### Improvements", *self.improvements])
        return "\n".join(lines)


def add_sources(results, sources):
    # Keep one ID per URL, even when a later search finds it again.
    evidence = []
    for item in results:
        url = item["link"].split("#")[0].rstrip("/")
        parts = urlsplit(url)
        if parts.scheme not in ("http", "https") or not parts.hostname:
            continue
        if url not in sources:
            sources[url] = f"S{len(sources) + 1}"
        evidence.append(f"[{sources[url]}] {item['title']} {url} {item.get('snippet', '')}")
    return "\n".join(evidence)


def check_citations(report, sources):
    # This checks references, not whether a source proves the statement.
    used = {}
    missing = []
    unknown = set()
    count = 0
    for line in report.splitlines():
        line = line.strip()
        if not line or line.startswith("#") or not any(c.isalpha() for c in line):
            continue
        count += 1
        ids = set(re.findall(r"\[(S\d+)\]", line))
        unknown.update(ids.difference(sources.values()))
        matches = {key: url for url, key in sources.items() if key in ids}
        used.update(matches)
        if not matches:
            missing.append(line)

    coverage = round(100 * (count - len(missing)) / count) if count else 0
    return used, missing, sorted(unknown), coverage


def make_pdf(topic, report):
    # Build the PDF in memory so different users never share a file.
    buffer = BytesIO()
    styles = getSampleStyleSheet()
    pages = [Paragraph(escape(topic), styles["Title"])]
    for line in report.splitlines():
        if not line.strip():
            continue
        style = "Heading2" if line.startswith("#") else "BodyText"
        text = line.lstrip("# ").replace("**", "")
        pages.append(Paragraph(escape(text), styles[style]))
    SimpleDocTemplate(buffer, title=topic).build(pages)
    return buffer.getvalue()
