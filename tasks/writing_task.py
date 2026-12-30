import textwrap

from crewai import Task


def create_writing_task(agent, analysis_task):
    return Task(
        agent=agent,

        description=textwrap.dedent("""
            Create a comprehensive, professional, accurate, and highly readable
            final report on the following topic:

            TOPIC:
            {topic}

            {depth}
            Original findings with source IDs:
            {findings}

            Cite each factual paragraph or bullet using [S1] style source IDs.
            Keep IDs exactly as given. Use one paragraph per claim.
            The app adds references automatically, so omit the references section
            and all URLs even if the outline below requests them.

            Your responsibility is to transform the research findings and analytical
            results from the previous tasks into a polished final report that is
            suitable for the intended reader.

            You have access to two important sources of information:

            1. Research findings produced by the Research Specialist
            2. Analytical findings produced by the Data Analyst

            Carefully review BOTH sources before writing the final report.

            Do not simply copy the research findings or reproduce the analytical
            report. Instead, synthesize the information into a coherent document
            that combines the strongest evidence, most important insights,
            significant findings, and useful conclusions.

            1. UNDERSTAND THE SOURCE MATERIAL

            Begin by carefully reviewing the complete research findings and
            analytical report.

            Identify:

            - The main research question
            - The purpose of the report
            - The most important research findings
            - The most important analytical insights
            - Significant statistics
            - Important trends
            - Important comparisons
            - Expert opinions
            - Major developments
            - Important relationships
            - Risks and challenges
            - Opportunities
            - Limitations
            - Areas of uncertainty
            - Final conclusions supported by the evidence

            Develop a complete understanding of the subject before writing.

            2. SYNTHESIZE RESEARCH AND ANALYSIS

            Combine the research findings and analytical findings into one
            coherent narrative.

            The final report should answer:

            - What is the topic?
            - Why is it important?
            - What does the research show?
            - What are the most important facts?
            - What patterns and trends were identified?
            - What do those patterns mean?
            - What are the major implications?
            - What challenges or risks exist?
            - What opportunities exist?
            - What conclusions can reasonably be drawn?
            - What recommendations are supported by the evidence?

            Do not treat the research and analysis as two separate reports.

            Integrate them naturally so that the analysis explains the significance
            of the research findings.

            3. CREATE A STRONG EXECUTIVE SUMMARY

            Begin the report with a concise but informative Executive Summary.

            The Executive Summary should provide the reader with a quick
            understanding of:

            - The purpose of the report
            - The topic being investigated
            - The most important findings
            - The most significant analytical insights
            - Major trends or developments
            - Key implications
            - The most important conclusions
            - Major recommendations, where appropriate

            The reader should be able to understand the central message of the
            report without reading every section.

            Do not introduce important conclusions in the Executive Summary that
            are not supported by the main body of the report.

            4. WRITE A CLEAR INTRODUCTION

            Introduce the topic clearly and provide sufficient background for
            the reader to understand the report.

            Explain:

            - What the topic is
            - Relevant background or history
            - Why the topic matters
            - Why the research was conducted
            - The scope of the report
            - The major questions being addressed

            Avoid unnecessary background information that does not contribute
            to understanding the subject.

            5. PRESENT THE MAIN FINDINGS

            Present the most important findings from the research in a logical
            order.

            Include relevant:

            - Facts
            - Statistics
            - Evidence
            - Developments
            - Expert opinions
            - Comparisons
            - Important observations

            Prioritize the most significant findings.

            Do not overwhelm the reader with every minor detail discovered during
            the research.

            Focus on information that contributes directly to understanding the
            topic and answering the research objectives.

            6. PRESENT ANALYSIS AND INSIGHTS

            Explain what the research findings actually mean.

            Use the Data Analyst's findings to explain:

            - Important patterns
            - Trends
            - Relationships
            - Differences
            - Comparisons
            - Significant changes
            - Anomalies
            - Implications
            - Broader meaning of the findings

            Do not merely repeat statistics.

            Explain why important statistics and findings matter.

            For example, instead of simply stating that a metric increased,
            explain the significance of that increase when the available evidence
            supports such an interpretation.

            Clearly distinguish between:

            - Established facts
            - Analytical interpretations
            - Expert opinions
            - Reasonable conclusions
            - Uncertain or speculative possibilities

            7. EXPLAIN COMPLEX INFORMATION CLEARLY

            Write for an intelligent reader who may not be an expert in the
            subject.

            When technical or complicated concepts appear:

            - Explain important terminology
            - Provide necessary context
            - Use simple language where possible
            - Provide examples when useful
            - Use comparisons when they improve understanding

            Do not unnecessarily simplify information to the point where accuracy
            is lost.

            The goal is to make complex information understandable without
            removing important meaning.

            8. USE STRUCTURED FORMATTING

            Organize the report using meaningful headings and subheadings.

            Use:

            - Headings
            - Subheadings
            - Short paragraphs
            - Bullet points
            - Numbered lists
            - Tables where appropriate
            - Highlighted statistics where useful

            Do not use formatting simply for decoration.

            Every structural element should make the report easier to understand.

            9. DISCUSS TRENDS AND DEVELOPMENTS

            Clearly explain important trends identified during the research and
            analysis.

            Where relevant, discuss:

            - Historical changes
            - Recent developments
            - Current trends
            - Emerging patterns
            - Future possibilities

            Clearly distinguish between established trends and predictions.

            Do not present forecasts or expert predictions as guaranteed outcomes.

            10. DISCUSS CHALLENGES AND RISKS

            Identify and explain the most important challenges or risks associated
            with the topic.

            Where supported by the evidence, discuss:

            - Current challenges
            - Potential risks
            - Limitations
            - Barriers
            - Uncertainties
            - Potential negative consequences

            Explain why each challenge matters rather than simply listing it.

            11. DISCUSS OPPORTUNITIES

            Identify meaningful opportunities supported by the research.

            Where appropriate, discuss:

            - Growth opportunities
            - Emerging technologies
            - Market opportunities
            - Strategic opportunities
            - Research opportunities
            - Areas for innovation
            - Future development opportunities

            Do not invent opportunities simply to make the report appear
            comprehensive.

            Recommendations and opportunities must be connected to the available
            evidence.

            12. PRESENT LIMITATIONS AND UNCERTAINTIES

            Be transparent about the limitations of the available research and
            analysis.

            Clearly identify:

            - Missing information
            - Conflicting evidence
            - Limited datasets
            - Potential source bias
            - Uncertain conclusions
            - Outdated information
            - Methodological limitations
            - Areas requiring further research

            Do not hide limitations simply because they make the report less
            conclusive.

            A professional report should clearly communicate what is known,
            what is reasonably inferred, and what remains uncertain.

            13. DEVELOP CONCLUSIONS

            Provide a clear conclusion that brings together the most important
            findings and analytical insights.

            The conclusion should answer:

            - What did the research establish?
            - What are the most important insights?
            - What patterns or trends matter most?
            - What are the broader implications?
            - What should the reader take away from the report?

            Do not introduce completely new information in the conclusion.

            The conclusion should synthesize information already established in
            the report.

            14. PROVIDE EVIDENCE-BASED RECOMMENDATIONS

            Where appropriate, provide practical recommendations based on the
            research and analysis.

            Each recommendation should:

            - Be directly related to the findings
            - Be realistic
            - Be clearly explained
            - Have supporting evidence
            - Address an identified opportunity, challenge, or need

            Avoid generic recommendations that could apply to any topic.

            If the evidence is insufficient to justify a recommendation, state
            that additional research may be required.

            15. HANDLE SOURCES AND REFERENCES

            Preserve the source information provided by the Research Specialist.

            Cite important factual claims, statistics, research findings, and
            expert opinions appropriately.

            Make it clear where significant information originated.

            Do not invent citations or sources.

            Do not create fake URLs, publications, researchers, organizations,
            quotations, or references.

            The app will append the Sources and References section.

            16. MAINTAIN PROFESSIONAL WRITING QUALITY

            The final report must be:

            - Accurate
            - Clear
            - Professional
            - Objective
            - Logical
            - Coherent
            - Well organized
            - Informative
            - Easy to understand
            - Free from unnecessary repetition

            Avoid:

            - Excessive jargon
            - Repetitive statements
            - Extremely long sentences
            - Unsupported claims
            - Excessive filler
            - Unnecessary complexity
            - Informal language unless appropriate
            - Overly dramatic language
            - Unsupported predictions

            Maintain a consistent tone throughout the report.

            17. FINAL QUALITY REVIEW

            Before completing the report, review the entire document.

            Verify that:

            - The report directly addresses {topic}.
            - The Executive Summary accurately represents the report.
            - The Introduction provides sufficient context.
            - The main findings are supported by the research.
            - Important analytical insights are clearly explained.
            - Important statistics are presented accurately.
            - Trends and patterns are explained rather than merely listed.
            - Conclusions are supported by the evidence.
            - Recommendations are connected to the findings.
            - Important limitations are acknowledged.
            - Sources are properly identified.
            - No information has been fabricated.
            - There is no unnecessary repetition.
            - The report flows logically from beginning to end.
            - The final document is easy for the intended reader to understand.

            FINAL REPORT STRUCTURE

            Unless the topic requires a different structure, organize the final
            report using the following format:

            1. Executive Summary

            2. Introduction
               - Background
               - Purpose
               - Scope

            3. Main Findings
               - Key facts
               - Important statistics
               - Major developments

            4. Analysis and Insights
               - Patterns
               - Trends
               - Comparisons
               - Relationships
               - Implications

            5. Challenges and Risks

            6. Opportunities

            7. Limitations and Uncertainties

            8. Conclusions

            9. Recommendations

            End after recommendations.

            FINAL OBJECTIVE

            Produce a polished final report that transforms the research and
            analytical findings into a coherent, informative, evidence-based
            document.

            The final report should not feel like a collection of separate
            research notes.

            It should read as a single professionally written report in which
            research provides the evidence, analysis provides the meaning, and
            the writing clearly communicates both to the reader.

            Your ultimate objective is to answer the reader's most important
            questions about {topic} clearly, accurately, and comprehensively.
        """),

        expected_output=(
            "A comprehensive, professionally written, well-structured final report "
            "on the requested topic. The report must include an Executive Summary, "
            "Introduction, Main Findings, Analysis and Insights, Trends and "
            "Developments, Challenges and Risks, Opportunities, Limitations and "
            "Uncertainties, Conclusions, Evidence-Based Recommendations, and "
            "citations. The final document must synthesize the "
            "research findings and analytical results rather than simply repeating "
            "them. All important factual claims, statistics, expert opinions, "
            "and conclusions must be grounded in the provided research and "
            "analysis, with uncertainty and limitations clearly acknowledged."
        ),

        context=[analysis_task],
    )
