"""Non-executing match/scope checks for native rules and disabled drafts.

Run: python .omp/agent/rule-drafts/test_rules.py
Requires the OMP CLI; snippets are passed only to ttsr test, never to a shell.
"""
import json
from pathlib import Path
import subprocess


def main():
    agent = Path(__file__).resolve().parent.parent
    rules = agent / "rules"
    drafts = agent / "rule-drafts"
    cases = [
        (rules / "no-broad-search.md", "rg needle /", True),
        (rules / "no-broad-search.md", "rg needle ./src", False),
        (rules / "no-sleep-to-wait.md", "sleep 5", True),
        (rules / "no-sleep-to-wait.md", "gh run watch 123 --exit-status", False),
        (drafts / "explicit-git-staging.md", "git add .", True),
        (drafts / "explicit-git-staging.md", "git add -A", True),
        (drafts / "explicit-git-staging.md", "git add --all", True),
        (drafts / "explicit-git-staging.md", "git add -- src/main.ts", False),
        (drafts / "secret-safe-output.md", "cat ~/.pi/agent/auth.json", True),
        (drafts / "secret-safe-output.md", "printenv", True),
        (drafts / "secret-safe-output.md", 'jq -r "keys[]" auth.json', False),
        (drafts / "secret-safe-output.md", "cat README.md", False),
        (drafts / "no-sleep-to-wait.md", "for i in $(seq 1 50); do sleep 12; done", True),
        (drafts / "no-sleep-to-wait.md", "gh run watch 123 --exit-status", False),
    ]
    count = 0
    for rule, snippet, positive in cases:
        for tool in ["bash", "read"]:
            completed = subprocess.run(
                ["omp", "ttsr", "test", "--json", "--rule", str(rule),
                 "--source", "tool", "--tool", tool, snippet],
                check=True, capture_output=True, text=True, timeout=15,
            )
            result = json.loads(completed.stdout)
            expected = positive and tool == "bash"
            assert bool(result["triggered"]) == expected, (rule.name, tool, snippet, result)
            count += 1
    print(f"PASS: {count} non-executing match and scope checks; drafts were not enabled.")


if __name__ == "__main__":
    main()
