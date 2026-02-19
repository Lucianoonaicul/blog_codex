from __future__ import annotations

import sys
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import app as app_module


@pytest.fixture()
def client() -> TestClient:
    test_client = TestClient(app_module.app)
    yield test_client
    test_client.close()


@pytest.fixture(autouse=True)
def reset_state():
    original_posts = [post.model_copy(deep=True) for post in app_module.posts_db]
    original_profile = app_module.current_profile

    yield

    app_module.posts_db = [post.model_copy(deep=True) for post in original_posts]
    app_module.current_profile = original_profile
