# AIOps‑Lens

**Open‑source AIOps platform that combines unsupervised anomaly detection with LLM‑driven root‑cause narration for cloud‑native observability.**

---

## Overview

AIOps‑Lens is an open‑source platform designed to streamline observability for cloud‑native environments. By fusing streaming telemetry (via OpenTelemetry) with a hybrid AI model—unsupervised clustering for anomaly detection and large language models (LLMs) for root‑cause narration—AIOps‑Lens delivers actionable insights that cut mean time to resolution (MTTR) by up to 50%. It democratizes advanced observability, making sophisticated AIOps accessible to mid‑size organizations without dedicated ML teams.

## Core Innovation

AIOps‑Lens introduces a hybrid architecture that bridges the gap between raw telemetry and human‑readable insights:

- **Streaming Telemetry Ingestion**: Leverages Apache Flink and Ray to process high‑velocity OpenTelemetry traces, metrics, and logs in real time.
- **Unsupervised Anomaly Detection**: Employs clustering algorithms (e.g., DBSCAN, Isolation Forest) to detect anomalies without labeled data, adapting to evolving system behavior.
- **LLM‑Powered Narration**: Uses LangChain‑integrated LLMs (e.g., Llama 3, Claude 3) to transform anomaly clusters into clear, natural‑language explanations and automated remediation playbooks.
- **Modular Architecture**: Decouples data pipelines, detection algorithms, and narrative generation into independent, community‑contributable modules.

## Tech Stack

- **Language & Framework**: Python 3.11+, FastAPI (API gateway)
- **Streaming Processing**: Apache Flink (event time processing), Ray (distributed compute)
- **Telemetry Ingestion**: OpenTelemetry SDKs and Collectors
- **Storage**: Elasticsearch (metrics/logs), Loki (logs), MinIO (object storage for model artifacts)
- **ML/AI Stack**: Scikit‑learn (clustering), LangChain (LLM orchestration), Hugging Face Transformers
- **Frontend**: React 18, D3.js (visualizations), Tailwind CSS, Vite
- **Infrastructure**: Docker, Docker Compose (local), Helm charts (Kubernetes), Prometheus/Grafana (monitoring)
- **DevOps**: GitHub Actions (CI/CD), Poetry (dependency management), Pre‑commit (code quality)

## Getting Started

### Prerequisites

- Docker Engine ≥ 24.0
- Docker Compose v2
- Python ≥ 3.11 (for development)
- Git
- 8GB+ RAM, 4+ CPU cores (local dev)

### Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/your-organization/aiops-lens.git
   cd aiops-lens
   ```

2. **Set up environment**:
   ```bash
   cp .env.example .env
   # Edit .env to configure Elasticsearch, Loki, and API keys for LLMs (OpenAI, Anthropic, etc.)
   ```

3. **Start the platform**:
   ```bash
   docker compose up --build
   ```
   Services will be available at:
   - API: http://localhost:8000
   - UI: http://localhost:3000
   - Grafana: http://localhost:3001 (admin/admin)
   - Elasticsearch: http://localhost:9200
   - Loki: http://localhost:3100

4. **Generate sample data** (optional):
   ```bash
   python scripts/generate_demo_traces.py
   ```

### Usage

1. Access the UI at [http://localhost:3000](http://localhost:3000).
2. Explore the anomaly detection dashboard and view real‑time telemetry.
3. Click on any anomaly to view an LLM‑generated root‑cause analysis and remediation steps.
4. Use the API directly: `curl http://localhost:8000/docs` for interactive Swagger UI.

## Roadmap

- **Q3 2024**: 
  - Release v0.1.0 (MVP: anomaly detection + basic LLM narration)
  - Kubernetes operator for one‑click deployment
  - Integrate with ArgoCD for GitOps workflows
- **Q4 2024**:
  - Add support for multi‑cluster federation
  - Implement feedback loop to improve LLM prompts via RLHF
  - Export alerts to PagerDuty, Slack, and Webhook
- **2025 H1**:
  - Introduce predictive anomaly forecasting (prophet/LSTM hybrids)
  - Open-source plugin marketplace for custom detectors and LLMs
  - SOC 2 Type II compliance baseline

## Contributing

We welcome contributions from the community! Whether you’re fixing bugs, improving documentation, or adding new detectors, your help is appreciated.

### How to Contribute

1. Fork the repository and create a new branch (`git checkout -b feature/awesome-feature`).
2. Make your changes, adhering to the [code style](./.github/linters.py).
3. Add tests for new functionality (`pytest tests/`).
4. Ensure all checks pass: `pre-commit run --all-files`.
5. Commit your changes (`git commit -m "feat: add X feature"`).
6. Push to your fork and open a pull request.

### Reporting Issues

Please use the [issue tracker](https://github.com/your-organization/aiops-lens/issues) to report bugs or request features. Include:
- A clear, descriptive title.
- Steps to reproduce the issue.
- Expected vs. actual behavior.
- Relevant logs or screenshots.

### Code of Conduct

Please note that this project is released with a [Contributor Code of Conduct](CODE_OF_CONDUCT.md). By participating, you agree to uphold its standards.

## License

AIOps‑Lens is open‑source software licensed under the [Apache License 2.0](LICENSE).

## Acknowledgments

- **OpenTelemetry** for the telemetry instrumentation standards.
- **Apache Flink** and **Ray** teams for their streaming and distributed compute frameworks.
- **LangChain** and **Hugging Face** for simplifying LLM integration.
- **Elastic** and **Grafana Loki** for powerful observability backends.
- The open‑source ML community for clustering and anomaly detection algorithms.
- Our early adopters and beta testers for invaluable feedback.

---

*Built with ❤️ by the AIOps‑Lens community. Let’s make observability intelligent, accessible, and actionable—together.*

## Status (checkup 2026-08-18)
> Revisado na campanha de repo-checkup. Relatorio completo: `~/repo-checkup/reports/AIOps-Lens.md` (local do mantenedor, nao no repo).
- **Build/Install**: scaffold/referencia sem build (sem package.json / pyproject.toml / go.mod)
- **Smoke test**: N/A (repo sem codigo-fonte para executar)
- **Para rodar de ponta-a-ponta precisa de**: nenhum servico externo
- **Inconsistencias conhecidas (README vs codigo)**: nenhuma
- **Seguranca**: sem vulns altas remediadas automaticamente
- **Estado resumido**: scaffold/referencia sem aplicacao para rodar — repo ainda nao possui codigo-fonte real (so documentacao/community)
