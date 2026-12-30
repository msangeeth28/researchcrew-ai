import os

import streamlit as st
from dotenv import load_dotenv
from reports import DEPTHS, make_pdf


load_dotenv()
st.set_page_config(page_title="ResearchForge AI", page_icon=":material/menu_book:", layout="centered")

with st.container(horizontal=True, horizontal_alignment="distribute", vertical_alignment="center"):
    st.title("ResearchForge AI", anchor=False)
    with st.popover("How it works"):
        st.write("The researcher searches the web. A second agent checks the findings and suggests improvements for up to three attempts.")
        st.write("The analyst compares the evidence, then the writer prepares a report with source links.")
        st.caption("Check the original sources before relying on a claim.")
st.divider()

# Check the settings before creating any agents.
for key in ["SERPER_API_KEY", "GOOGLE_API_KEY", "GEMINI_MODEL"]:
    if not os.getenv(key, "").strip():
        st.error(f"Please add {key} to your .env file.")
        st.stop()

# Keep the topic and depth together. Press Enter to start a search.
with st.form("research", border=False):
    topic = st.text_input("Research topic", placeholder="How is solar power changing India's electricity supply?", key="topic")
    with st.container(horizontal=True, horizontal_alignment="distribute", vertical_alignment="bottom"):
        depth = st.segmented_control(
            "Research depth", list(DEPTHS), default="Intermediate", required=True, key="depth",
            help="Basic gives a brief overview. Intermediate compares findings. Detailed explores trends and different perspectives."
        )
        start = st.form_submit_button("Start research", type="primary", key="start")

if start:
    # Clear the old result before starting a new topic.
    st.session_state.pop("result", None)
    if not topic.strip():
        st.warning("Please enter a research topic.")
    else:
        status = st.status("Research in progress", expanded=True)

        def show_progress(message):
            status.update(label=message)
            status.write(message)

        try:
            from crew import research_crew

            st.session_state.result = research_crew.kickoff(
                inputs={"topic": topic, "depth": depth}, progress=show_progress
            )
            status.update(label="Report generated", state="complete", expanded=False)
        except Exception as error:
            status.update(label="Research stopped", state="error")
            st.error(f"Could not finish research ({type(error).__name__}). Check your Gemini model, Google API key and Serper key.")

# Keep downloads and tabs available when Streamlit reruns the page.
if "result" not in st.session_state:
    # Choosing a sample fills the topic without spending any API credits.
    def choose_topic(example):
        st.session_state.topic = example

    st.divider()
    st.caption("Try a question")
    for example in [
        "How are AI tools changing entry-level software jobs?",
        "Why do some cities stay hotter than others at night?",
        "What limits battery life in electric vehicles?"
    ]:
        st.button(example, type="tertiary", icon=":material/north_west:",
                  on_click=choose_topic, args=(example,))
    st.stop()

result = st.session_state.result
best = result["best"]
st.divider()
st.header(result["topic"], anchor=False)
st.caption(f"{result['depth']} research · Using attempt {best['number']}")
if not best["passed"]:
    st.warning("No attempt passed every check. Review this draft before using it.")

score, sources, coverage, attempts = st.columns(4)
score.metric("Research score", f"{best['audit'].score:g}/100")
sources.metric("Cited sources", len(result["sources"]))
coverage.metric("Lines with citations", f"{result['coverage']}%")
attempts.metric("Attempts", f"{len(result['attempts'])}/3")

report, evidence, quality, notes = st.tabs(["Report", "Sources", "Quality", "Notes"])

with report:
    with st.container(horizontal=True):
        try:
            pdf = make_pdf(result["topic"], result["report"])
            st.download_button("Download PDF", pdf, "final_report.pdf", "application/pdf")
        except Exception:
            st.warning("PDF export failed. The Markdown version is available.")
        st.download_button("Download Markdown", result["report"], "final_report.md", "text/markdown")
    st.markdown(result["report"])

with evidence:
    st.caption("Coverage counts non-heading text lines with a known search ID. Check the links yourself to confirm the claims.")
    if result["unknown"]:
        st.warning("Unknown source IDs — " + ", ".join(result["unknown"]))
    for key, url in result["sources"].items():
        st.write(f"{key} · {url}")
    with st.expander(f"Lines to review without recognized citations ({len(result['missing'])})"):
        for line in result["missing"]:
            st.text(line)

with quality:
    for attempt in result["attempts"]:
        st.subheader(f"Attempt {attempt['number']}")
        st.markdown(attempt["audit"].markdown())
    st.download_button("Download selected evaluation", best["audit"].markdown(),
                       "research_quality_report.md", "text/markdown")

with notes:
    for title, content, filename in [
        ("Research findings", best["findings"], "research_findings.md"),
        ("Analysis", result["analysis"], "analysis_report.md")
    ]:
        with st.expander(title):
            st.download_button(f"Download {title}", content, filename, "text/markdown")
            st.markdown(content)
