import os
import unittest
from unittest.mock import patch

from reports import Evaluation, add_sources, check_citations, make_pdf


class ResearchTests(unittest.TestCase):
    def test_sources(self):
        sources = {}
        add_sources([{"title": "Example", "link": "https://example.org/" },
                     {"title": "Same page", "link": "https://example.org/#intro"}], sources)
        self.assertEqual(len(sources), 1)
        check = check_citations("# Heading\nA [S1]\nB [S9]", sources)
        self.assertEqual(check, ({"S1": "https://example.org"}, ["B [S9]"], ["S9"], 50))

    def test_invalid_scores(self):
        for mark in [-1, 11]:
            with self.assertRaises(ValueError):
                Evaluation(scores=[mark] * 10, decision="PASS", issues=[], improvements=[])

    def test_missing_citations(self):
        from crew import format_references
        links = {"https://example.org": "S1"}
        footer = format_references({}, links)
        self.assertIn("not cited", footer)
        self.assertIn("https://example.org", footer)
        self.assertIn("No web sources", format_references({}, {}))

    def test_pdf(self):
        self.assertTrue(make_pdf("Test & demo", "## Findings\nA < B").startswith(b"%PDF"))

    # Use real CrewAI tasks with fake answers so no API credits are spent.
    def simulate(self, grades):
        from crewai import Agent
        from crew import research_crew
        answers = []
        for number, (mark, decision) in enumerate(grades, 1):
            audit = Evaluation(scores=[mark] * 10, decision=decision,
                               issues=["Missing dates"], improvements=["Check dates"])
            answers.extend([f"Findings {number} [S1]", audit.model_dump_json()])
        answers.extend(["Analysis [S1]", "Final [S1]\nNeeds review"])

        search = {"organic": [{"title": "Example", "link": "https://example.org"}]}
        with patch("crew.SerperDevTool.run", return_value=search), patch.object(
            Agent, "execute_task", side_effect=answers
        ) as agent:
            result = research_crew.kickoff({"topic": "Testing", "depth": "Detailed"})
            descriptions = [call.kwargs["task"].description for call in agent.call_args_list]
            self.assertIn("1500", descriptions[0])
            self.assertIn("Check dates", descriptions[2])
            self.assertIn(result["best"]["findings"], descriptions[-1])
            return result

    @patch.dict(os.environ, {"SERPER_API_KEY": "fake", "GOOGLE_API_KEY": "fake",
                             "GEMINI_MODEL": "gemini-3.1-flash-lite"})
    def test_retries(self):
        result = self.simulate([(9, "FAIL"), (8, "PASS")])
        self.assertEqual(result["best"]["number"], 2)
        result = self.simulate([(6, "REVIEW"), (7, "REVIEW"), (5, "FAIL")])
        self.assertEqual(result["best"]["number"], 2)
        self.assertIn("Draft", result["report"])
        self.assertIn("[S1] <https://example.org>", result["report"])
