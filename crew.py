import os

# Keep development runs local unless tracing is explicitly enabled.
os.environ.setdefault("CREWAI_TRACING_ENABLED", "false")

from crewai import Crew
from crewai.tools import tool
from crewai_tools import SerperDevTool

from agents.research_agent import create_research_agent
from agents.research_evaluator import create_research_evaluator
from agents.data_analyst import create_data_analyst
from agents.content_writer import create_content_writer
from tasks.research_task import create_research_task
from tasks.research_quality_task import create_research_quality_task
from tasks.analysis_task import create_analysis_task
from tasks.writing_task import create_writing_task
from reports import DEPTHS, add_sources, check_citations


def create_search_tool(sources):
    # Only real search results get a source ID. Each run has its own dictionary.
    serper = SerperDevTool()

    @tool("search_web")
    def search(query: str) -> str:
        """Find web evidence for a query and return numbered sources."""
        results = serper.run(search_query=query)
        return add_sources(results.get("organic", []), sources) or "No results. Try another query."

    return search


class LoopingResearchCrew:
    def kickoff(self, inputs, progress=print):
        topic = inputs["topic"].strip()
        depth = inputs.get("depth", "Intermediate")
        target, words, focus = DEPTHS[depth]
        instructions = (
            f"{depth}: {focus} Aim for {target} distinct cited sources and "
            f"a final report of about {words} words. Prioritize this depth over the outline."
        )
        sources = {}
        attempts = []
        search = create_search_tool(sources)
        # Give the researcher real links even if the model skips its tool call.
        progress("Collecting initial sources")
        evidence = search.run(query=topic)
        feedback = f"Start with these search results and keep their source IDs:\n{evidence}"
        best = None

        # Step 1: Research and evaluate up to three times.
        for number in range(1, 4):
            progress(f"Attempt {number} · Searching for evidence")
            researcher = create_research_agent(search)
            evaluator = create_research_evaluator()
            research = create_research_task(researcher)
            review = create_research_quality_task(evaluator, research)
            research.callback = lambda output: progress("Evaluating research quality")

            crew = Crew(agents=[researcher, evaluator], tasks=[research, review])
            result = crew.kickoff(inputs={"topic": topic, "depth": instructions, "feedback": feedback})
            findings = result.tasks_output[0].raw
            audit = result.tasks_output[1].pydantic
            if audit is None:
                raise ValueError("The evaluator did not return ten valid scores.")

            used, missing, unknown, _ = check_citations(findings, sources)
            passed = audit.score >= 80 and audit.decision == "PASS" and bool(used) and not unknown
            attempt = {"number": number, "audit": audit, "findings": findings, "passed": passed,
                       "sources": sources.copy()}
            attempts.append(attempt)
            progress(f"Attempt {number} · {audit.score}/100 · {audit.decision}")

            # Prefer a passing attempt. Otherwise keep the highest score for review.
            if passed or best is None or audit.score > best["audit"].score:
                best = attempt
            if passed:
                break

            feedback = (
                f"Improve these previous findings:\n{findings}\n"
                f"Evaluator feedback:\n{audit.markdown()}\n"
                f"Recognized sources: {len(used)}. Unknown IDs: {unknown}. "
                f"Lines missing citations: {len(missing)}. Search for missing evidence "
                "and return complete revised findings with valid source IDs."
            )

        # Step 2: Pass the selected research directly to both downstream agents.
        progress(f"Analyzing attempt {best['number']}")
        analyst = create_data_analyst()
        writer = create_content_writer()
        analysis = create_analysis_task(analyst)
        writing = create_writing_task(writer, analysis)
        analysis.callback = lambda output: progress("Writing the final report")
        crew = Crew(agents=[analyst, writer], tasks=[analysis, writing])
        result = crew.kickoff(inputs={
            "topic": topic, "depth": instructions,
            "findings": best["findings"], "evaluation": best["audit"].markdown()
        })

        # Step 3: Match the writer's citations against the search results.
        report = result.raw
        used, missing, unknown, coverage = check_citations(report, best["sources"])
        if not best["passed"]:
            report = "**Draft — research did not pass all quality checks.**\n\n" + report
        if unknown or not used:
            report = "**Check references — missing or unknown source IDs.**\n\n" + report

        report += format_references(used, best["sources"])

        return {
            "topic": topic, "depth": depth, "attempts": attempts, "best": best,
            "analysis": result.tasks_output[0].raw, "report": report,
            "sources": used, "missing": missing, "unknown": unknown, "coverage": coverage
        }


def format_references(used, sources):
    # Never present an uncited search result as proof of a claim.
    lines = ["", "", "## Sources and References", ""]
    if not sources:
        return "\n".join(lines + ["No web sources were returned. Try another search."])
    for key, url in used.items():
        lines.append(f"- [{key}] <{url}>")
    if len(used) < len(sources):
        lines.extend(["", "### Search results not cited in the report", ""])
        for url, key in sources.items():
            if key not in used:
                lines.append(f"- [{key}] <{url}>")
    return "\n".join(lines)


research_crew = LoopingResearchCrew()
