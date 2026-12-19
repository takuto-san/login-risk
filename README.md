## ディレクトリ構成

```text
.
├── .dockerignore
├── .gitignore
├── Dockerfile
├── README.md
├── pyproject.toml
├── docs
│   ├── architecture.html
│   └── architecture.svg
├── src
│   └── login_risk
│       ├── __init__.py
│       ├── decision
│       │   └── __init__.py
│       └── detection
│           ├── __init__.py
│           ├── login_trend
│           │   └── __init__.py
│           └── risk_score
│               ├── __init__.py
│               ├── models.py
│               └── score.py
└── tests
    └── detection
        └── risk_score
            └── test_score.py
```

## アーキテクチャ

![login-risk アーキテクチャ](docs/architecture.svg)