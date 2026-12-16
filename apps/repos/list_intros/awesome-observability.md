---
slug: awesome-observability
source: adriannovegil/awesome-observability
updated: 2026-12-16
reviewed_by: Browse Awesome editors
title: About Awesome Observability
---

[adriannovegil/awesome-observability](https://github.com/adriannovegil/awesome-observability) is a list of tools and references for monitoring and observability. GitHub user adriannovegil started it in 2019 and has made most of its commits. The README opens with a short explainer on how observability differs from monitoring and on its three signals: logs, metrics and traces.

The 18 numbered sections follow a telemetry pipeline: Best Practices, General Tools, Collect, Load Generators and Synthetic Traffic, Transport, Collector, Storage (time-series, tracing, search and other databases), Visualization (dashboards, tracing, uptime) and Processing and Analyze and Act (alerts, triggers, anomaly detection). After those come newer sections on LLM & AI Observability and GPU Observability, then APM, Service Mesh, Observability as a Service, Examples and Sandboxes, and References.

Picks from this list for common jobs:

- **Aggregate logs without full-text indexing:** [Grafana Loki](https://github.com/grafana/loki), under Collector → Logging.
- **Store distributed traces in object storage:** [Grafana Tempo](https://github.com/grafana/tempo), under Storage → Tracing.
- **Route and silence Prometheus alerts:** [Alertmanager](https://github.com/prometheus/alertmanager), under Alerts.
- **Run an OpenTelemetry-native APM in one package:** [SigNoz](https://github.com/SigNoz/signoz), under Application Performance Monitoring.
- **Trace and evaluate LLM calls:** [Langfuse](https://github.com/langfuse/langfuse), under LLM & AI Observability.

**Caveat:** several core projects, including Prometheus, Grafana, Jaeger and OpenTelemetry, are linked to their websites rather than their GitHub repositories, so they don't appear in the table below even though the list covers them. Some tools appear in more than one section, and a number of older entries are [archived](/lists/awesome-observability/?archived=yes), so check activity before you adopt one.
