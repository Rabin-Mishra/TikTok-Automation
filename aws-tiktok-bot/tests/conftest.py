"""Shared fixtures. Modules use paths relative to aws-tiktok-bot/, so tests run from there."""
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent


@pytest.fixture(autouse=True)
def _run_from_project_root(monkeypatch):
    monkeypatch.chdir(ROOT)


@pytest.fixture(autouse=True)
def _no_real_notifications(monkeypatch):
    # config.py loads .env, which may hold a real NTFY_TOPIC; tests must never send.
    monkeypatch.delenv("NTFY_TOPIC", raising=False)


@pytest.fixture
def sample_service():
    return {
        "id": 1, "name": "EC2", "full_name": "Amazon Elastic Compute Cloud",
        "category": "Compute", "difficulty": "beginner",
        "description": "Virtual servers in the cloud",
        "use_cases": ["web hosting", "batch processing", "HPC"],
        "related_services": ["EBS", "VPC", "Auto Scaling"],
    }
