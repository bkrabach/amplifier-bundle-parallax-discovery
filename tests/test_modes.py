"""Tests for Parallax Discovery investigation phase modes.

Verifies YAML frontmatter structure and linear transition graph:
  discovery → verification → adversarial → synthesis
"""

import os
import yaml
import pytest

MODES_DIR = os.path.join(os.path.dirname(__file__), os.pardir, "modes")

EXPECTED_MODES = ["discovery", "verification", "adversarial", "synthesis"]


def load_mode(name: str) -> tuple[dict, str]:
    """Load a mode file, returning (frontmatter_dict, body_text)."""
    path = os.path.join(MODES_DIR, f"{name}.md")
    assert os.path.exists(path), f"Mode file not found: {path}"

    with open(path) as f:
        content = f.read()

    # Parse YAML frontmatter between --- delimiters
    assert content.startswith("---"), f"{name}.md must start with ---"
    parts = content.split("---", 2)
    assert len(parts) >= 3, (
        f"{name}.md must have YAML frontmatter between --- delimiters"
    )

    frontmatter = yaml.safe_load(parts[1])
    body = parts[2].strip()
    return frontmatter, body


class TestModeFilesExist:
    """All four mode files must exist."""

    @pytest.mark.parametrize("mode_name", EXPECTED_MODES)
    def test_mode_file_exists(self, mode_name: str):
        path = os.path.join(MODES_DIR, f"{mode_name}.md")
        assert os.path.exists(path), f"Missing mode file: modes/{mode_name}.md"


class TestModeYAMLStructure:
    """Each mode file must have correct YAML frontmatter structure."""

    @pytest.mark.parametrize("mode_name", EXPECTED_MODES)
    def test_has_mode_section(self, mode_name: str):
        fm, _ = load_mode(mode_name)
        assert "mode" in fm, f"{mode_name}.md frontmatter must have 'mode' key"

    @pytest.mark.parametrize("mode_name", EXPECTED_MODES)
    def test_has_required_fields(self, mode_name: str):
        fm, _ = load_mode(mode_name)
        mode = fm["mode"]
        for field in ["name", "description", "shortcut", "default_action"]:
            assert field in mode, f"{mode_name}.md missing required field: {field}"

    @pytest.mark.parametrize("mode_name", EXPECTED_MODES)
    def test_name_matches_filename(self, mode_name: str):
        fm, _ = load_mode(mode_name)
        assert fm["mode"]["name"] == mode_name

    @pytest.mark.parametrize("mode_name", EXPECTED_MODES)
    def test_shortcut_matches_name(self, mode_name: str):
        fm, _ = load_mode(mode_name)
        assert fm["mode"]["shortcut"] == mode_name

    @pytest.mark.parametrize("mode_name", EXPECTED_MODES)
    def test_default_action_is_allow(self, mode_name: str):
        fm, _ = load_mode(mode_name)
        assert fm["mode"]["default_action"] == "allow", (
            f"{mode_name}.md default_action must be 'allow'"
        )

    @pytest.mark.parametrize("mode_name", EXPECTED_MODES)
    def test_gate_policy_is_warn(self, mode_name: str):
        fm, _ = load_mode(mode_name)
        assert fm["mode"].get("gate_policy") == "warn", (
            f"{mode_name}.md gate_policy must be 'warn'"
        )


class TestLinearTransitionGraph:
    """The transition graph must be strictly linear:
    discovery → verification → adversarial → synthesis (terminal)
    """

    def test_discovery_transitions_to_verification_only(self):
        fm, _ = load_mode("discovery")
        assert fm["mode"]["allowed_transitions"] == ["verification"]

    def test_verification_transitions_to_adversarial_only(self):
        fm, _ = load_mode("verification")
        assert fm["mode"]["allowed_transitions"] == ["adversarial"]

    def test_adversarial_transitions_to_synthesis_only(self):
        fm, _ = load_mode("adversarial")
        assert fm["mode"]["allowed_transitions"] == ["synthesis"]

    def test_synthesis_has_no_transitions(self):
        fm, _ = load_mode("synthesis")
        assert fm["mode"]["allowed_transitions"] == []


class TestAllowClear:
    """Only synthesis (terminal) allows clearing. All others must not."""

    @pytest.mark.parametrize("mode_name", ["discovery", "verification", "adversarial"])
    def test_non_terminal_modes_disallow_clear(self, mode_name: str):
        fm, _ = load_mode(mode_name)
        assert fm["mode"]["allow_clear"] is False, (
            f"{mode_name}.md must have allow_clear: false"
        )

    def test_synthesis_allows_clear(self):
        fm, _ = load_mode("synthesis")
        assert fm["mode"]["allow_clear"] is True, (
            "synthesis.md must have allow_clear: true (terminal mode)"
        )


class TestModeBodyContent:
    """Each mode must have substantive guidance in the body."""

    @pytest.mark.parametrize("mode_name", EXPECTED_MODES)
    def test_body_is_not_empty(self, mode_name: str):
        _, body = load_mode(mode_name)
        assert len(body) > 100, f"{mode_name}.md body must have substantive guidance"

    def test_discovery_references_triplicate(self):
        _, body = load_mode("discovery")
        assert "triplicate" in body.lower() or "three agent" in body.lower()

    def test_discovery_references_workspace(self):
        _, body = load_mode("discovery")
        assert ".investigation" in body or "investigation workspace" in body.lower()

    def test_verification_references_evidence(self):
        _, body = load_mode("verification")
        assert "file:line" in body.lower() or "evidence" in body.lower()

    def test_adversarial_references_execution(self):
        _, body = load_mode("adversarial")
        assert "execution" in body.lower()

    def test_synthesis_references_deliverables(self):
        _, body = load_mode("synthesis")
        assert "deliverable" in body.lower() or "context transfer" in body.lower()
