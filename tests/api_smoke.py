import sys
from pathlib import Path

from fastapi.testclient import TestClient

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from services.causal_api.app.main import app


def main() -> None:
    client = TestClient(app)
    assert client.get("/health").status_code == 200
    assert client.get("/api/control-tower").status_code == 200
    assert client.get("/api/experiments").status_code == 200
    assert client.get("/api/experiments/exp-ltv-upsell-022").status_code == 200
    assert client.post("/api/command/plan", json={"prompt": "shift traffic to the geo winner"}).status_code == 200
    print("api smoke passed")


if __name__ == "__main__":
    main()

