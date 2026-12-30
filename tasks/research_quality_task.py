import textwrap

from crewai import Task
from reports import Evaluation


def create_research_quality_task(agent, research_task):
    return Task(
        agent=agent,

        description=textwrap.dedent("""
            Evaluate the quality of the research produced for:

            TOPIC:
            {topic}

            The research report is available from the previous research task.

            Your role is ONLY to audit the research quality. Do not rewrite,
            expand, or conduct new research.

            Evaluate the report using these dimensions:

            1. Relevance (10%)
               - Does it directly answer the topic?
               - Are the important aspects covered?

            2. Completeness (15%)
               - Does it cover the key background, findings, trends,
                 developments, challenges, limitations, and conclusions
                 relevant to the topic?

            3. Source Quality (15%)
               - Are sources credible, authoritative, and appropriate?
               - Prefer government, academic, institutional, official,
                 and reputable news sources.

            4. Source Diversity (10%)
               - Are there multiple independent and meaningful sources?
               - Are important claims dependent on a single source?

            5. Evidence / Citation Support (15%)
               - Are important factual claims, statistics, and conclusions
                 supported by identifiable sources?
               - Estimate citation coverage as a percentage.

            6. Source Recency (10%)
               - Is the information sufficiently current for the topic?
               - Do not penalize older sources when historical evidence
                 is appropriate.

            7. Fact vs Opinion (5%)
               - Are facts, statistics, expert opinions, predictions,
                 interpretations, and speculation clearly distinguished?

            8. Uncertainty Handling (5%)
               - Does the research acknowledge conflicting evidence,
                 limitations, uncertainty, missing information, or bias
                 where relevant?

            9. Structural Quality (5%)
               - Is the research organized, readable, and useful for
                 downstream analysis?

            10. Analytical Value (10%)
                - Does it provide useful statistics, comparisons, trends,
                  relationships, observations, and limitations for analysis?

            Score each dimension from 0 to 10.

            Python calculates the weighted total.

            Decision:
            PASS   = sufficiently reliable and complete
            REVIEW = useful but has important weaknesses
            FAIL   = major evidence, source, completeness, or reliability problems

            Do not fabricate sources, statistics, verification, or evidence.
            Evaluate ONLY the research provided by the previous task.

            {depth}
            Return the ten scores in the order above, plus your decision,
            main issues and specific improvements for the next search.
        """),
        expected_output="Ten dimension scores, decision, issues and improvements.",

        context=[research_task],
        output_pydantic=Evaluation,
    )
