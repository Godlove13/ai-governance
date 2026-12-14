# AI Model Card Template

> **Purpose:** This standardized Model Card documents an AI system's technical lineage, risk classification, fairness testing, and human-in-the-loop (HITL) controls prior to production deployment. Aligned with **NIST AI RMF** and **EU AI Act** transparency requirements.

---

## 1. Model Overview & Metadata

| Field | Details |
| :--- | :--- |
| **Model / System Name** | `[e.g., Customer Support Triage Agent v1.2]` |
| **Version & Release Date** | `[e.g., v1.2.0 — YYYY-MM-DD]` |
| **System Owner (Business)** | `[Name, Title, Department]` |
| **Technical Owner (Engineering)** | `[Name, Title, Team]` |
| **Model Type / Architecture** | `[e.g., Fine-tuned LLM / RAG Pipeline / XGBoost Classifier]` |
| **Base Model / Vendor (if applicable)** | `[e.g., Llama 3.1 70B / Internal Custom Model]` |
| **EU AI Act Risk Tier** | `[ ] Unacceptable  [ ] High  [ ] Limited  [ ] Minimal` |
| **Deployment Environment** | `[e.g., Cloud API / Internal VPC / Batch Pipeline]` |

---

## 2. Intended Use & Boundaries

* **Primary Business Objective:** `[Describe the specific problem this system solves and its target users.]`
* **Intended Decisions / Outputs:** `[e.g., Generates draft responses for human review; scores leads 1–100.]`
* **Out-of-Scope / Prohibited Uses:**
  * `[e.g., Must NOT be used for automated hiring, credit denial, or clinical diagnosis without licensed review.]`
  * `[e.g., Not validated for languages outside English and Spanish.]`

---

## 3. Data Lineage & Privacy Controls

Document all datasets used for training, fine-tuning, retrieval (RAG), and evaluation.

| Dataset Name | Source System | Purpose (Train / Eval / RAG) | Contains PII / PHI? | Anonymization / Masking Applied |
| :--- | :--- | :--- | :--- | :--- |
| `[Dataset A]` | `[e.g., Enterprise Data Warehouse]` | `[Training]` | `[Yes / No]` | `[e.g., Tokenized / Synthetic / Masked]` |
| `[Dataset B]` | `[e.g., Curated Knowledge Base]` | `[RAG]` | `[Yes / No]` | `[e.g., PII Redaction Pipeline]` |

* **Data Quality & Freshness Checks:** `[Describe automated schema validation, null checks, or freshness SLAs enforced upstream.]`
* **Data Retention & Consent:** `[Confirm data usage rights, opt-out compliance, and retention windows.]`
* **Confidentiality Safeguards:** `[e.g., Zero data retention (ZDR) agreement with vendor; no proprietary data used for public model training.]`

---

## 4. Performance, Bias & Robustness Testing

### Core Performance Metrics
| Metric | Target Threshold | Observed Result | Test Dataset |
| :--- | :--- | :--- | :--- |
| `[e.g., Accuracy / F1 / Faithfulness]` | `[e.g., >= 0.90]` | `[e.g., 0.93]` | `[Holdout Eval Set v2]` |
| `[e.g., Hallucination Rate]` | `[e.g., < 2%]` | `[e.g., 1.1%]` | `[Red-Team Eval Set]` |
| `[e.g., Latency (p95)]` | `[e.g., < 1.5s]` | `[e.g., 1.1s]` | `[Load Test]` |

### Bias, Fairness & Security Evaluation
* **Protected / Subgroup Testing:** `[List demographic, geographic, or segment slices tested and confirm whether performance disparities exceeded acceptable thresholds.]`
* **Adversarial & Red-Team Testing (LLMs / Agents):**
  * [ ] Prompt injection & jailbreak resistance tested
  * [ ] PII / sensitive data leakage prevention verified
  * [ ] Toxicity and harmful output filters validated
* **Known Limitations & Failure Modes:** `[Document edge cases where performance degrades or outputs require extra scrutiny.]`

---

## 5. Human-in-the-Loop (HITL) Guardrails

* **Oversight Level:** `[ ] Human-in-the-Loop (approval required before action)  [ ] Human-on-the-Loop (monitoring with override)  [ ] Automated with periodic audit`
* **Confidence / Escalation Thresholds:** `[e.g., Any prediction below 0.85 confidence or involving >$5,000 is automatically routed to a human reviewer.]`
* **Override & Kill-Switch Mechanism:** `[Explain how operators can reject an output, roll back the model, or disable the endpoint immediately.]`
* **User Transparency:** `[Specify how end users are informed they are interacting with an AI system.]`

---

## 6. Post-Deployment Monitoring & Incident Response

* **Drift & Quality Monitoring:** `[e.g., Weekly automated evaluation on sampled production logs; alerts triggered on >5% accuracy or distribution drift.]`
* **Audit Logging:** `[Confirm prompts, outputs, model version, and human override actions are logged for traceability.]`
* **Review Cadence:** `[e.g., Quarterly governance review or upon major model/data update.]`
* **Incident Escalation Path:** `[Link to AI Incident Response Runbook and contact for AI Governance Council / Security team.]`

---

## 7. Governance Sign-Off

| Role | Reviewer Name | Status | Date |
| :--- | :--- | :--- | :--- |
| **Technical Lead** | `[Name]` | `[ ] Approved` | `[YYYY-MM-DD]` |
| **Data Privacy / Legal** | `[Name]` | `[ ] Approved` | `[YYYY-MM-DD]` |
| **AI Governance / Risk** | `[Name]` | `[ ] Approved` | `[YYYY-MM-DD]` |
