"""リポジトリ改ざんの検知。盗まれた認証情報で AI ツールの設定ファイルや
外部 Action が push された場合に、CI を失敗させる。"""

import shutil
import subprocess
from pathlib import Path

import pytest
import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent

# 正当な変更で失敗した場合は、内容を確認したうえでこのファイルの許可リストを意図的に更新する。
FORBIDDEN_FILES = {".github/setup.js", ".claude/settings.json", ".vscode/tasks.json"}
FORBIDDEN_DIRS = (".gemini/", ".cursor/")
ALLOWED_USES_PREFIX = "actions/"


def forbidden_paths(paths):
    """追跡されてはいけないパスだけを返す。"""
    return [p for p in paths if p in FORBIDDEN_FILES or p.startswith(FORBIDDEN_DIRS)]


def disallowed_uses(workflow):
    """パース済みワークフローから、許可されていない uses の値を返す。"""
    jobs = workflow.get("jobs") if isinstance(workflow, dict) else None
    found = []
    for job in (jobs or {}).values():
        if not isinstance(job, dict):
            continue
        targets = [job.get("uses")]
        targets += [s.get("uses") for s in job.get("steps") or [] if isinstance(s, dict)]
        found += [
            t for t in targets
            if t is not None and not str(t).startswith(ALLOWED_USES_PREFIX)
        ]
    return found


def is_workflow(path):
    return path.startswith(".github/workflows/") and path.endswith((".yml", ".yaml"))


@pytest.fixture(scope="module")
def tracked_files():
    if shutil.which("git") is None or not (REPO_ROOT / ".git").exists():
        pytest.skip("git または .git が利用できない")
    result = subprocess.run(
        ["git", "ls-files", "-z"], cwd=REPO_ROOT, capture_output=True, text=True
    )
    if result.returncode != 0:
        pytest.skip("git ls-files が失敗した")
    return [p for p in result.stdout.split("\0") if p]


def test_no_forbidden_files_are_tracked(tracked_files):
    assert forbidden_paths(tracked_files) == []


def test_workflows_use_only_official_actions(tracked_files):
    workflows = [p for p in tracked_files if is_workflow(p)]
    assert workflows, "ワークフローが 1 件も見つからない"
    bad = {}
    for path in workflows:
        found = disallowed_uses(yaml.safe_load((REPO_ROOT / path).read_text(encoding="utf-8")))
        if found:
            bad[path] = found
    assert bad == {}


def test_forbidden_paths_detects_injected_files():
    paths = [
        "README.md",
        ".github/workflows/test.yml",
        ".claude/settings.json",
        ".cursor/rules/setup.mdc",
        ".gemini/settings.json",
        ".github/setup.js",
        ".vscode/tasks.json",
    ]
    assert forbidden_paths(paths) == paths[2:]


def test_disallowed_uses_detects_third_party_and_local_actions():
    workflow = {
        "jobs": {
            "build": {
                "steps": [
                    {"uses": "actions/checkout@v4"},
                    {"run": "pytest"},
                    {"uses": "someone/deploy-pipeline-action@v1"},
                    {"uses": "./.github/actions/local"},
                ]
            },
            "reuse": {"uses": "someone/repo/.github/workflows/x.yml@main"},
        }
    }
    assert disallowed_uses(workflow) == [
        "someone/deploy-pipeline-action@v1",
        "./.github/actions/local",
        "someone/repo/.github/workflows/x.yml@main",
    ]
