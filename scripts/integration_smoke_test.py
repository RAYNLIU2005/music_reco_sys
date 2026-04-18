import sys
import time

import requests


BASE_URL = "http://localhost:8888"


def wait_for(url, timeout=180):
    deadline = time.time() + timeout
    while time.time() < deadline:
        try:
            response = requests.get(url, timeout=5)
            if response.ok:
                return response
        except requests.RequestException:
            pass
        time.sleep(3)
    raise RuntimeError("service did not become ready: %s" % url)


def main():
    wait_for("http://localhost:8000/health")
    wait_for("%s/recommend/song?userId=7&style=rock&size=1" % BASE_URL)

    recommendation = requests.get(
        "%s/recommend/song" % BASE_URL,
        params={"userId": 7, "style": "rock", "size": 3},
        timeout=10,
    )
    recommendation.raise_for_status()
    payload = recommendation.json()
    assert payload["code"] == 200
    assert len(payload["data"]) >= 1
    assert payload["data"][0]["id"] == 6

    first_song = payload["data"][0]
    action = requests.get(
        "%s/song/playAction" % BASE_URL,
        params={"userId": 7, "style": first_song.get("style", "rock"), "songId": first_song["id"]},
        timeout=10,
    )
    action.raise_for_status()
    action_payload = action.json()
    assert action_payload["code"] == 200
    assert action_payload["data"] is True

    print("integration smoke test passed")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print("integration smoke test failed:", exc)
        sys.exit(1)
