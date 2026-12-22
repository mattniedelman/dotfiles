"""Non-executing match/scope checks for the four operational rules.

Run: python .omp/agent/rule-tests/test_rules.py
Requires the OMP CLI; snippets are passed only to ttsr test, never to a shell.
"""
import json
from pathlib import Path
import subprocess


def main():
    agent = Path(__file__).resolve().parent.parent
    rules = agent / "rules"
    cases = [
        (rules / "no-broad-search.md", "rg needle /", True),
        (rules / "no-broad-search.md", "rg needle ./src", False),
        (rules / "no-broad-search.md", 'rg needle "/"', True),
        (rules / "no-broad-search.md", "rg needle / -n", True),
        (rules / "no-broad-search.md", "rg needle /;echo complete", True),
        (rules / "no-broad-search.md", "rg needle /|head", True),
        (rules / "no-broad-search.md", "rg needle /\necho complete", True),
        (rules / "no-broad-search.md", "rg needle /tmp/x", False),
        (rules / "no-broad-search.md", "rg needle ./src\necho /", False),
        (rules / "no-broad-search.md", "rg needle ./src; echo /", False),
        (rules / "no-broad-search.md", "rg needle ~", True),
        (rules / "no-broad-search.md", "rg needle $HOME", True),
        (rules / "no-broad-search.md", "printf '%s\\n' rg needle /", True),
        (rules / "no-sleep-to-wait.md", "sleep 5", True),
        (rules / "no-sleep-to-wait.md", "gh run watch 123 --exit-status", False),
        (rules / "explicit-git-staging.md", "git add .", True),
        (rules / "explicit-git-staging.md", "git add -A", True),
        (rules / "explicit-git-staging.md", "git add --all", True),
        (rules / "explicit-git-staging.md", "git add -- src/main.ts", False),
        (rules / "explicit-git-staging.md", "git add .\necho complete", True),
        (rules / "explicit-git-staging.md", "git add src/main.ts\necho .", False),
        (rules / "secret-safe-output.md", "cat ~/.pi/agent/auth.json", True),
        (rules / "secret-safe-output.md", "printenv", True),
        (rules / "secret-safe-output.md", 'jq -r "keys[]" auth.json', False),
        (rules / "secret-safe-output.md", "cat README.md", False),
        (rules / "secret-safe-output.md", 'cat "auth.json"', True),
        (rules / "secret-safe-output.md", "cat README.md\necho auth.json", False),
        (rules / "no-sleep-to-wait.md", "echo start;sleep 5", True),
        (rules / "no-sleep-to-wait.md", "echo start\nsleep 5", True),
        (rules / "no-sleep-to-wait.md", "for i in $(seq 1 50); do sleep 12; done", True),
        (rules / "no-sleep-to-wait.md", "for i in {1..50}; do wait; done", True),
        (rules / "no-sleep-to-wait.md", "for file in src/*.go; do echo $file; done", False),
        (rules / "explicit-git-staging.md", "printf '%s\\n' git add .", True),
        (rules / "secret-safe-output.md", "printf '%s\\n' cat fixture/auth.json", True),
        (rules / "no-sleep-to-wait.md", "printf '%s\\n' sleep 5", True),
        (rules / "no-broad-search.md", "rg needle ~/projects/org/repo", False),
        (rules / "no-broad-search.md", "find $HOME/.config/mise -name '*.toml'", False),
        (rules / "no-broad-search.md", "find /home/matt-niedelman -maxdepth 6", True),
        (rules / "explicit-git-staging.md", "git add -A; git status", True),
        (rules / "explicit-git-staging.md", "git -C repo add -A", True),
        (rules / "explicit-git-staging.md", "git add ./src/main.ts", False),
        (rules / "secret-safe-output.md", "cat .env.local", True),
        (rules / "secret-safe-output.md", "cat .env;ls", True),
    ]
    count = 0
    for rule, snippet, positive in cases:
        inputs = [snippet, json.dumps({"command": snippet, "timeout": 5}, separators=(",", ":"))]
        for value in inputs:
            for tool in ["bash", "read"]:
                completed = subprocess.run(
                    ["omp", "ttsr", "test", "--json", "--rule", str(rule),
                     "--source", "tool", "--tool", tool, value],
                    check=True, capture_output=True, text=True, timeout=15,
                )
                result = json.loads(completed.stdout)
                expected = positive and tool == "bash"
                assert bool(result["triggered"]) == expected, (rule.name, tool, value, result)
                count += 1
    print(f"PASS: {count} non-executing match and scope checks for operational rules.")


if __name__ == "__main__":
    main()
