"""Tests for bash escaping safety in parallax-discovery recipe.

Verifies that template variables ({{...}}) are interpolated safely in bash steps:
- setup-summary uses printf with single quotes instead of double-quoted echo
- create-workspace uses a unique heredoc delimiter instead of bare EOF

Context: Template variables like {{topics}} are interpolated BEFORE bash sees the
string. When values contain double quotes (e.g., JSON arrays of topic strings),
echo "{{topics}}" breaks bash parsing. The fix is to use printf '%s\\n' '{{topics}}'
which safely handles any content including double quotes.
"""

import os
import re

import yaml

RECIPE_PATH = os.path.join(
    os.path.dirname(__file__), os.pardir, "recipes", "parallax-discovery.yaml"
)


def load_recipe() -> dict:
    with open(RECIPE_PATH) as f:
        return yaml.safe_load(f)


def find_step(recipe: dict, step_id: str) -> dict | None:
    for stage in recipe.get("stages", []):
        for step in stage.get("steps", []):
            if step.get("id") == step_id:
                return step
    return None


class TestSetupSummaryEscaping:
    """setup-summary must not use double-quoted echo with template variables.

    Template variables are interpolated before bash runs. If a value like
    {{topics}} contains double quotes (e.g., JSON array), then
      echo "  Topics: {{topics}}"
    becomes:
      echo "  Topics: ["skills mechanism", "recipes mechanism"]"
    which breaks bash string parsing.
    """

    def setup_method(self):
        recipe = load_recipe()
        step = find_step(recipe, "setup-summary")
        assert step is not None, "setup-summary step not found in recipe"
        self.command = step["command"]

    def test_no_double_quoted_echo_for_topics(self):
        """echo \"...{{topics}}...\" breaks when topics contain double quotes."""
        # Match: echo "anything {{topics}} anything"
        assert not re.search(r'echo\s+"[^"]*\{\{topics\}\}[^"]*"', self.command), (
            "setup-summary uses echo with double-quoted {{topics}} — "
            "topics is a JSON array that may contain double quotes; "
            "use: printf '  Topics:      %s\\n' '{{topics}}' instead"
        )

    def test_no_double_quoted_echo_for_target(self):
        """echo \"...{{target}}...\" breaks when target contains double quotes."""
        assert not re.search(r'echo\s+"[^"]*\{\{target\}\}[^"]*"', self.command), (
            "setup-summary uses echo with double-quoted {{target}} — "
            "target description may contain double quotes; "
            "use: printf '  Target:      %s\\n' '{{target}}' instead"
        )

    def test_no_double_quoted_echo_for_target_status(self):
        """echo \"...{{target_status}}...\" breaks when value contains double quotes."""
        assert not re.search(
            r'echo\s+"[^"]*\{\{target_status\}\}[^"]*"', self.command
        ), (
            "setup-summary uses echo with double-quoted {{target_status}} — "
            "use: printf '  %s\\n' '{{target_status}}' instead"
        )

    def test_printf_used_for_topics(self):
        """printf with single-quoted args safely handles any content."""
        assert "printf" in self.command and "{{topics}}" in self.command, (
            "setup-summary must use printf to print {{topics}} safely"
        )

    def test_printf_used_for_target(self):
        """printf with single-quoted args safely handles any content."""
        assert "printf" in self.command and "{{target}}" in self.command, (
            "setup-summary must use printf to print {{target}} safely"
        )

    def test_printf_used_for_target_status(self):
        """printf with single-quoted args safely handles any content."""
        assert "printf" in self.command and "{{target_status}}" in self.command, (
            "setup-summary must use printf to print {{target_status}} safely"
        )


class TestCreateWorkspaceHeredoc:
    """create-workspace heredoc must use a unique delimiter, not bare 'EOF'.

    After template interpolation, {{target}} becomes the actual target string.
    If that string contains a line that is just 'EOF', bash terminates the
    heredoc early. Using a more unique delimiter like MANIFEST_END avoids this.
    """

    def setup_method(self):
        recipe = load_recipe()
        step = find_step(recipe, "create-workspace")
        assert step is not None, "create-workspace step not found in recipe"
        self.command = step["command"]

    def test_no_bare_eof_heredoc(self):
        """<< EOF risks premature termination if interpolated content has a line 'EOF'."""
        assert "<< EOF" not in self.command, (
            "create-workspace uses '<< EOF' as heredoc delimiter — "
            "use a more unique delimiter like MANIFEST_END to reduce the risk "
            "of premature heredoc termination if template variable content "
            "contains a line that reads 'EOF'"
        )

    def test_uses_unique_heredoc_delimiter(self):
        """A unique delimiter like MANIFEST_END is much safer than bare EOF."""
        assert re.search(r"<<\s+MANIFEST_END", self.command), (
            "create-workspace should use '<< MANIFEST_END' as heredoc delimiter"
        )
