"""Ask a model the ten questions with no documents attached."""

import json
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parent
QUESTIONS = ROOT / "questions.json"
ANSWERS = ROOT / "baseline_answers.json"
ENV_PATH = ROOT / ".env"


def load_env(path):
    if not path.exists():
        raise SystemExit(
            "Missing .env. Add MODEL_API_KEY, MODEL_BASE_URL, and MODEL_NAME. "
            ".env stays off GitHub."
        )
    values = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        values[key.strip()] = value.strip().strip('"').strip("'")
    missing = [name for name in ("MODEL_API_KEY", "MODEL_BASE_URL", "MODEL_NAME") if not values.get(name)]
    if missing:
        raise SystemExit("Add these to .env: " + ", ".join(missing))
    return values


def ask_model(env, question):
    url = env["MODEL_BASE_URL"].rstrip("/") + "/chat/completions"
    body = {
        "model": env["MODEL_NAME"],
        "temperature": 0,
        "messages": [
            {
                "role": "system",
                "content": (
                    "Answer the question from your own knowledge. "
                    "No documents are attached. If you do not know, say you do not know."
                ),
            },
            {"role": "user", "content": question},
        ],
    }
    request = Request(
        url,
        data=json.dumps(body).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {env['MODEL_API_KEY']}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    try:
        with urlopen(request, timeout=60) as response:
            payload = json.loads(response.read().decode("utf-8"))
    except HTTPError as error:
        detail = error.read().decode("utf-8", "replace")
        raise SystemExit(f"The model request failed ({error.code}). {detail[:300]}") from error
    except URLError as error:
        raise SystemExit(f"Could not reach the model at {url}. {error.reason}") from error
    return payload["choices"][0]["message"]["content"].strip()


def main():
    env = load_env(ENV_PATH)
    questions = json.loads(QUESTIONS.read_text(encoding="utf-8"))
    results = []
    for item in questions:
        answer = ask_model(env, item["question"])
        results.append(
            {
                "question": item["question"],
                "model_answer": answer,
                "model": env["MODEL_NAME"],
            }
        )
        print(item["question"])
    ANSWERS.write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
    print(f"Saved {len(results)} answers to {ANSWERS.name}")


if __name__ == "__main__":
    main()
