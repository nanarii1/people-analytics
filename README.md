# People Analytics

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square) ![People%20Analytics](https://img.shields.io/badge/People%20Analytics-218B83?style=flat-square) [![CI](https://github.com/nanarii1/people-analytics/actions/workflows/test.yml/badge.svg)](https://github.com/nanarii1/people-analytics/actions/workflows/test.yml)

A workforce reporting demonstration using fictional department-level data to track headcount, hiring, turnover and absence.

## Architecture
```mermaid
flowchart LR
    CSV --> Validation --> Aggregation --> JSON
    Aggregation --> HTML[Monthly report]
```

| Indicator | Definition |
|---|---|
| Closing headcount | Opening headcount + hires − exits |
| Turnover | Exits / average monthly headcount |
| Absence | Absence days / scheduled days |

Department values are reconciled to company totals; rates use weighted denominators rather than averaging percentages.

```bash
python analytics.py
python -m unittest discover -s tests -v
```

Open [docs/index.html](docs/index.html) locally. See the [sample JSON](docs/report.json). The fixture is intentionally small and entirely fictional. Monthly rates are not annualized. No employee identifiers, protected characteristics or individual decisions are included; a real implementation needs privacy thresholds and technical governance.

Independent learning project, initially developed with AI assistance for review and practice.

**PT-BR:** análise de indicadores agregados de gestão de pessoas, turnover, absenteísmo e headcount.
