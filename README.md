# Customer Communication NLP

Classify sentiment, urgency and topic in customer messages and extract the most informative sentence for agent review.

Synthetic learning project built to practise the target role skills. All data is synthetic; no employer, customer or personal data is used.

## Architecture

```mermaid
flowchart LR
  N0[Customer messages] --> N1
  N1[Cleaning and token checks] --> N2
  N2[Sentiment urgency and topic] --> N3
  N3[Extractive summary] --> N4
  N4[Agent review queue]
```

## Run

```bash
python3 main.py
python3 -m unittest -v
```

## Design notes

Standard library only, deterministic inputs, explicit decision rules and human review for sensitive or low confidence outcomes. Tests cover the core calculation, an edge case and the decision or alert rule.

## Metrics and monitoring

In production I would log input completeness, decision rates, latency, errors, alert precision and review outcomes, compare versions on held out cases, and keep an audit trail before acting on automated recommendations.
