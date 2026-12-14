# EU AI Act & NIST AI RMF Risk Assessment Template

> **Purpose:** Use this checklist to classify an AI system's regulatory risk tier under the **EU AI Act** and map required governance controls to the **NIST AI Risk Management Framework (AI RMF)**.

---

## 1. System Identification

| Field | Details |
| :--- | :--- |
| **System Name** | `[e.g., Automated Claims Triage Model]` |
| **Business Owner** | `[Name / Department]` |
| **Technical Lead** | `[Name / Team]` |
| **Assessment Date** | `[YYYY-MM-DD]` |
| **Deployment Geography** | `[e.g., US, EU, Global]` |

---

## 2. Step 1: EU AI Act Risk Tier Classification

Check all boxes that apply. The **highest** checked tier determines the system's classification.

### 🔴 Tier 1: Unacceptable Risk (Prohibited)
*If any box is checked, **STOP**—the use case is prohibited under the EU AI Act.*
- [ ] Social scoring by public authorities or private entities leading to detrimental treatment.
- [ ] Subliminal manipulation or exploitation of vulnerabilities (age, disability, socio-economic status).
- [ ] Real-time remote biometric identification in publicly accessible spaces (outside narrow legal exceptions).
- [ ] Untargeted scraping of facial images from the internet or CCTV to build facial recognition databases.
- [ ] Emotion recognition in the workplace or educational institutions (outside medical/safety reasons).

### 🟠 Tier 2: High Risk (Strict Compliance Required)
*Systems impacting fundamental rights, safety, or access to essential services.*
- [ ] **Employment & HR:** Resume screening, candidate ranking, promotion/termination decisions, or worker monitoring.
- [ ] **Essential Services:** Credit scoring, loan underwriting, health/life insurance risk pricing, or emergency dispatch.
- [ ] **Healthcare & Safety:** Safety components of regulated medical devices or critical infrastructure.
- [ ] **Education:** Admissions, exam grading, or student behavior monitoring.
- [ ] **Law Enforcement / Migration / Justice:** Risk assessments, polygraphs, or evidence evaluation.

### 🟡 Tier 3: Limited Risk (Transparency Obligations)
- [ ] **Chatbots / AI Agents:** Users interact directly with an AI system (must clearly disclose AI interaction).
- [ ] **Generative AI / Synthetic Media:** Generates or manipulates audio, image, video, or text (must label/watermark outputs where applicable).

### 🟢 Tier 4: Minimal / No Risk (Voluntary Best Practices)
- [ ] Internal productivity tools, spam filters, inventory optimization, or recommendation engines with no material impact on individual rights.

---

## 3. Step 2: NIST AI RMF Control Mapping

Based on your tier above, verify the required controls across the four NIST AI RMF functions:

| NIST Function | Control Requirement | High Risk | Limited Risk | Minimal Risk | Status |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **GOVERN** | Documented AI Owner & Governance Sign-off | Required | Required | Recommended | `[ ]` |
| **GOVERN** | Third-Party / Vendor AI Risk Review completed | Required | Required | Recommended | `[ ]` |
| **MAP** | Completed Model Card & Intended Use boundaries | Required | Required | Optional | `[ ]` |
| **MAP** | Data Lineage & PII/PHI privacy impact check | Required | Required | Recommended | `[ ]` |
| **MEASURE** | Pre-deployment bias, fairness & subgroup testing | Required | Recommended | Optional | `[ ]` |
| **MEASURE** | Adversarial / Red-Team testing (prompt injection, leakage) | Required | Required | Optional | `[ ]` |
| **MANAGE** | Human-in-the-Loop (HITL) oversight & override switch | Required | Recommended | Optional | `[ ]` |
| **MANAGE** | Post-deployment drift monitoring & incident runbook | Required | Recommended | Optional | `[ ]` |

---

## 4. Final Determination & Sign-Off

* **Assigned Risk Tier:** `[ ] Unacceptable  [ ] High  [ ] Limited  [ ] Minimal`
* **Conditions for Approval:** `[List any mandatory mitigations required before go-live.]`
* **Reviewer Signature & Date:** `[Name — YYYY-MM-DD]`
