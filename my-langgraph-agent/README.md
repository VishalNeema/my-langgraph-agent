# my-langgraph-agent

A minimal LangGraph agent, ready to run locally and to deploy on DigitalOcean
as a framework agent. No DigitalOcean-specific imports — the graph in
`my_agent/agent.py` is a plain LangGraph app.

## Repository layout

- `langgraph.json` — declares dependencies and maps the graph name `agent` to
  the compiled graph object in `my_agent/agent.py`.
- `requirements.txt` — Python dependencies (used instead of `pyproject.toml`
  since both would otherwise conflict; only one should be present).
- `my_agent/agent.py` — the graph. Exposes `agent`, the object returned by
  `.compile()`.
- `do-agent-spec.yaml` — the DigitalOcean agent spec for deploying this repo.

## Run it locally

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
pip install langgraph-cli[inmem]

cp .env.example .env   # then add your OPENAI_API_KEY
langgraph dev
```

This opens LangGraph Studio against your local graph so you can send it
messages and inspect the run.

## Publish to GitHub

```bash
cd my-langgraph-agent
git init
git add .
git commit -m "Initial LangGraph agent"
git branch -M main
git remote add origin https://github.com/vishalneema/my-langgraph-agent.git
git push -u origin main
```

Create the empty `my-langgraph-agent` repo under your GitHub account first
(github.com/new), set it to **Public**, then run the commands above.

## Deploy on DigitalOcean

1. After pushing, get the exact commit SHA that should be deployed:
   ```bash
   git rev-parse HEAD
   ```
2. Paste that SHA into `do-agent-spec.yaml` under `FRAMEWORK_REPO_SHA`
   (a branch name will not work — DigitalOcean pins to this exact commit).
3. Fill in `HARNESS_INFERENCE_API_KEY` with your DigitalOcean API key.
4. Apply the spec with `doctl` (or the DigitalOcean console):
   ```bash
   doctl genai agent create --spec do-agent-spec.yaml
   ```
   (exact command/flags depend on your `doctl` version — check
   `doctl genai agent create --help`.)

Whenever you push new commits you want deployed, update
`FRAMEWORK_REPO_SHA` to the new commit hash and re-apply the spec.
