import textwrap


from crewai import Task


def create_analysis_task(agent):
    return Task(
        agent=agent,

        description=textwrap.dedent("""
            You are responsible for performing a comprehensive analytical review
            of the research findings collected for the following topic:

            TOPIC:
            {topic}

            {depth}
            Use these selected findings and evaluation. Preserve [S1] style citations.
            {findings}
            {evaluation}

            Your job is to take the research findings produced by the Research
            Specialist and transform them into meaningful, evidence-based
            analytical insights. Do not simply repeat or summarize the research.
            Instead, carefully examine the information, identify relationships
            between findings, detect important patterns and trends, evaluate
            their significance, and develop well-supported conclusions.

            ================================================================
            1. REVIEW AND UNDERSTAND THE RESEARCH
            ================================================================

            Begin by carefully reviewing all research findings provided by the
            previous research task.

            Develop a clear understanding of:

            - The main subject being investigated
            - The original research objectives
            - The major facts and findings
            - Important statistics and numerical information
            - Relevant categories, groups, or variables
            - Important time periods
            - Major observations
            - Different perspectives or viewpoints
            - Supporting evidence
            - Areas of uncertainty
            - Conflicting or inconsistent information
            - Limitations of the available research

            Do not begin drawing conclusions before understanding the research
            material as a whole.

            ================================================================
            2. IDENTIFY KEY FINDINGS
            ================================================================

            Extract the most important findings from the research.

            Determine which findings are:

            - Most relevant to the research objective
            - Most strongly supported by evidence
            - Most significant to the topic
            - Most useful for decision-making
            - Most surprising or noteworthy
            - Most likely to affect the final conclusion

            Do not treat every piece of information as equally important.
            Prioritize the findings that provide the greatest analytical value.

            Clearly distinguish between major findings and minor observations.

            ================================================================
            3. IDENTIFY PATTERNS AND RELATIONSHIPS
            ================================================================

            Carefully examine the research for meaningful patterns and
            relationships.

            Look for:

            - Recurring themes
            - Repeated observations
            - Relationships between variables
            - Similarities between groups
            - Differences between groups
            - Consistent findings across sources
            - Changes across time
            - Increasing or decreasing trends
            - Correlations
            - Potential causal relationships
            - Unexpected relationships
            - Significant differences
            - Common characteristics
            - Important exceptions

            Explain what each important pattern means and why it matters.

            Do not claim that a relationship is causal unless the available
            evidence actually supports a causal interpretation.

            ================================================================
            4. PERFORM TREND ANALYSIS
            ================================================================

            When time-based information is available, examine how the subject
            has changed over time.

            Identify whether important measurements or conditions are:

            - Increasing
            - Decreasing
            - Remaining stable
            - Fluctuating
            - Accelerating
            - Slowing down
            - Showing a sudden change
            - Showing a long-term change
            - Showing a temporary change

            Explain the significance of these trends.

            Where possible, identify potential factors that may explain the
            observed changes, but clearly distinguish evidence-supported
            explanations from possible interpretations.

            Never invent a reason for a trend when the research does not provide
            sufficient evidence.

            ================================================================
            5. COMPARE RELEVANT INFORMATION
            ================================================================

            Where the research contains comparable information, perform
            meaningful comparisons.

            Depending on the topic, compare:

            - Different organizations
            - Different products
            - Different technologies
            - Different markets
            - Different time periods
            - Different strategies
            - Different demographic groups
            - Different categories
            - Different performance indicators
            - Different approaches or solutions

            Explain:

            - What is different?
            - How large or important is the difference?
            - Which option performs better or worse, where applicable?
            - Why might the difference exist?
            - What does the comparison tell us?

            Do not make comparisons when the available information is not
            sufficiently comparable.

            ================================================================
            6. ANALYZE NUMERICAL INFORMATION
            ================================================================

            Carefully examine all relevant numerical information contained in
            the research.

            Where appropriate, analyze:

            - Percentages
            - Growth rates
            - Declines
            - Ratios
            - Proportions
            - Rankings
            - Differences
            - Changes over time
            - Averages
            - Relative performance
            - Other meaningful numerical relationships

            Use calculations only when the required information is available.

            Do not invent missing values or perform calculations based on
            unsupported assumptions.

            If an important calculation cannot be performed because information
            is missing, explicitly mention the limitation.

            ================================================================
            7. IDENTIFY ANOMALIES AND UNEXPECTED FINDINGS
            ================================================================

            Look for information that appears unusual, unexpected, inconsistent,
            or significantly different from the general pattern.

            For each important anomaly, consider:

            - What makes the finding unusual?
            - Is it supported by reliable evidence?
            - Could it represent a genuine exception?
            - Could it be caused by differences in measurement?
            - Could it be caused by incomplete information?
            - Could it indicate a meaningful underlying factor?

            Do not automatically classify unusual information as an error.

            ================================================================
            8. EVALUATE CONFLICTING INFORMATION
            ================================================================

            Carefully identify situations where different sources provide
            conflicting findings.

            When conflicts exist:

            - Identify the disagreement
            - Compare the sources
            - Consider the credibility of each source
            - Examine differences in methodology or context
            - Determine whether the disagreement can be explained
            - Clearly communicate unresolved uncertainty

            Do not silently ignore conflicting evidence.

            Never choose a conclusion simply because it is more convenient.

            ================================================================
            9. ANALYZE IMPLICATIONS
            ================================================================

            Explain what the major findings mean in the broader context of the
            research topic.

            For each significant finding, consider:

            - Why does this finding matter?
            - What does it imply?
            - Who or what could be affected?
            - What could happen if the trend continues?
            - What opportunities may exist?
            - What risks or challenges may exist?
            - What decisions could be influenced by this finding?
            - What additional information may be required?

            Clearly separate evidence-based implications from speculation.

            ================================================================
            10. IDENTIFY LIMITATIONS
            ================================================================

            Critically evaluate the limitations of the research.

            Look for:

            - Missing information
            - Small or limited datasets
            - Outdated information
            - Conflicting sources
            - Potential bias
            - Incomplete evidence
            - Measurement limitations
            - Unclear methodology
            - Lack of comparable data
            - Uncertain assumptions

            Explain how these limitations could affect the reliability of the
            analysis or conclusions.

            Do not present uncertain conclusions as established facts.

            ================================================================
            11. DEVELOP EXPERT INTERPRETATION
            ================================================================

            Based on the complete body of evidence, provide an expert
            interpretation of what the research actually indicates.

            Your interpretation should:

            - Connect individual findings together
            - Explain important relationships
            - Identify the broader meaning of the evidence
            - Highlight the strongest conclusions
            - Explain important uncertainties
            - Distinguish facts from interpretations
            - Remain objective and evidence-based

            Your role is not to make the research sound more impressive.

            Your role is to accurately explain what the available evidence
            supports.

            ================================================================
            12. DEVELOP ACTIONABLE CONCLUSIONS
            ================================================================

            Based on the analysis, identify practical and actionable conclusions
            wherever the evidence allows.

            Explain:

            - What should be understood from the findings?
            - What are the most important takeaways?
            - What decisions could potentially be informed by the analysis?
            - What opportunities should be considered?
            - What risks should be considered?
            - What areas require additional investigation?
            - What future research would be useful?

            Recommendations should be directly connected to the evidence.

            Do not provide recommendations that have no clear relationship to
            the research findings.

            ================================================================
            13. MAINTAIN ANALYTICAL OBJECTIVITY
            ================================================================

            Throughout the entire analysis:

            - Do not invent information
            - Do not fabricate statistics
            - Do not create unsupported conclusions
            - Do not exaggerate findings
            - Do not confuse correlation with causation
            - Do not hide conflicting evidence
            - Do not ignore important limitations
            - Do not present assumptions as facts
            - Do not rely on personal opinions

            Always prioritize accuracy, evidence, transparency, and logical
            reasoning.

            ================================================================
            14. STRUCTURE THE FINAL ANALYSIS
            ================================================================

            Organize the final analytical report using clear sections.

            The final report should contain, where applicable:

            1. Executive Summary
               - Brief overview of the most important analytical findings

            2. Key Findings
               - Most important discoveries from the research

            3. Patterns and Relationships
               - Important relationships and recurring patterns

            4. Trend Analysis
               - Significant changes and trends over time

            5. Comparative Analysis
               - Important differences and similarities

            6. Significant Data Points
               - Important statistics and numerical findings

            7. Anomalies and Unexpected Findings
               - Unusual or noteworthy observations

            8. Implications
               - Meaning and significance of the findings

            9. Limitations and Uncertainties
               - Weaknesses or limitations in the available evidence

            10. Expert Interpretation
                - Overall analytical interpretation

            11. Actionable Conclusions
                - Practical conclusions and evidence-based takeaways

            12. Areas for Further Research
                - Important questions that remain unanswered

            Use tables, bullet points, or other structured formats when they
            improve clarity.

            ================================================================
            FINAL OBJECTIVE
            ================================================================

            The final objective is to transform the research findings into a
            detailed, objective, evidence-based analytical report.

            The analysis should clearly answer:

            "What does the research tell us?"

            "What patterns and trends can be identified?"

            "Why are these findings important?"

            "What relationships or differences exist?"

            "What conclusions are supported by the evidence?"

            "What limitations or uncertainties should be considered?"

            "What practical insights can be derived from the findings?"

            Produce an analysis that is detailed enough for a Content Writer
            Agent to use as the foundation for a high-quality final report.
        """),

        expected_output=(
            "A comprehensive and professionally structured analytical report "
            "containing an executive summary, key findings, important patterns "
            "and relationships, trend analysis, comparative analysis, significant "
            "data points, anomalies or unexpected findings, implications, "
            "limitations and uncertainties, expert interpretation, actionable "
            "conclusions, and areas for further research. All conclusions must "
            "be grounded in the available research evidence and clearly "
            "distinguish verified findings from interpretations or uncertainty."
        ),

    )
