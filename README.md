# Secure Pipeline Demo

A small project for the **Cyber Security: DevOps Specialization** 

It shows how a DevSecOps pipeline catches security flaws automatically, before code reaches production.

## What is inside

| File | Purpose |
|---|---|
| `app.py` | A tiny Flask web app (one page that looks up users in a SQLite database) |
| `requirements.txt` | The Python libraries the app uses |
| `.github/workflows/security.yml` | The security pipeline (runs on every push to main and every pull request) |
| `.pre-commit-config.yaml` | A local check that blocks secrets before they are even committed |

## The pipeline

| Step | Tool | Type | What it catches |
|---|---|---|---|
| 1 | Gitleaks | Secret scanning | Passwords and API keys written in the code |
| 2 | Bandit | SAST (static analysis) | Insecure code patterns such as SQL injection |
| 3 | pip-audit | SCA (dependency scanning) | Libraries with known vulnerabilities |

`main` is protected: a pull request can only be merged when all three checks pass.

## The experiment

1. **Version 1** contained three deliberate flaws: a hard-coded API key, a SQL injection, and an outdated `requests` library. The pipeline failed and reported all three.
2. **Version 2** fixed them: the key moved to an environment variable, the query became parameterised, and the library was updated. The pipeline passed.

## Run it locally

```
pip install -r requirements.txt
python app.py
```

Then open http://127.0.0.1:5000/user?name=alice
