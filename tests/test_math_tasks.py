import os
import time
import pytest
import requests


def required_env(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise RuntimeError(f"Missing required env var: {name}")
    return value


OKTETO_NAMESPACE = required_env("OKTETO_NAMESPACE")          # e.g. "math-operations"
OKTETO_DOMAIN = required_env("OKTETO_DOMAIN")          # e.g. "demo.okteto.dev"
BASE_URL = f"https://web-{OKTETO_NAMESPACE}.{OKTETO_DOMAIN}"


def submit_task(path: str, n: int) -> str:
    resp = requests.post(f"{BASE_URL}{path}", data={"N": n}, timeout=10)
    assert resp.status_code == 200

    payload = resp.json()
    assert isinstance(payload, dict)
    assert "task_id" in payload
    assert isinstance(payload["task_id"], str) and payload["task_id"]

    return payload["task_id"]


def wait_for_result(task_id: str, max_wait_seconds: int = 30) -> dict:
    deadline = time.time() + max_wait_seconds

    while time.time() < deadline:
        resp = requests.get(f"{BASE_URL}/result/", params={"task_id": task_id}, timeout=10)
        assert resp.status_code == 200

        payload = resp.json()
        assert isinstance(payload, dict)
        assert "status" in payload

        if payload["status"] not in ("PENDING", "STARTED"):
            return payload

        time.sleep(1)

    pytest.fail("Task did not complete within timeout")


@pytest.mark.parametrize(
    "path,n",
    [
        ("/prime/", 10),
        ("/fibonacci/", 10),
        ("/summatory/", 10),
    ],
)
def test_math_task_flow(path, n):
    task_id = submit_task(path, n)

    result = wait_for_result(task_id)

    # Adjust these expectations if your API differs
    assert result["status"] == "completed"
    assert "result" in result
