"""Pytest配置和fixture"""
import pytest
from fastapi.testclient import TestClient

from app.main import app


@pytest.fixture
def client():
    """测试客户端fixture"""
    return TestClient(app)

