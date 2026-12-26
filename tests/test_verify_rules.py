import unittest

from scripts.verify_rules import (
    CANONICAL_SOURCE,
    MOBILE_BOUNDARY,
    RULES,
    validate_readme_content,
)


def valid_readme():
    return "\n".join((*RULES, CANONICAL_SOURCE, MOBILE_BOUNDARY))


class VerifyRulesTests(unittest.TestCase):
    def test_accepts_complete_contract(self):
        self.assertEqual(validate_readme_content(valid_readme()), [])

    def test_reports_missing_rule_without_echoing_rule_text(self):
        content = "\n".join((*RULES[1:], CANONICAL_SOURCE, MOBILE_BOUNDARY))
        errors = validate_readme_content(content)
        self.assertEqual(len(errors), 1)
        self.assertIn("position 1", errors[0])

    def test_requires_canonical_source_link(self):
        content = "\n".join((*RULES, MOBILE_BOUNDARY))
        self.assertIn("canonical The-Rules source link is missing", validate_readme_content(content))

    def test_requires_mobile_workflow_boundary(self):
        content = "\n".join((*RULES, CANONICAL_SOURCE))
        self.assertIn("mobile workflow limitation statement is missing", validate_readme_content(content))


if __name__ == "__main__":
    unittest.main()
