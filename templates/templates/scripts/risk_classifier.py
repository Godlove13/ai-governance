#!/usr/bin/env python3
"""
AI Governance Risk Classifier (EU AI Act & NIST AI RMF)
A lightweight CLI tool to classify an AI use case into an EU AI Act risk tier
and output the corresponding NIST AI RMF governance checklist.
"""

from datetime import date


def ask_yes_no(prompt: str) -> bool:
    while True:
        answer = input(f"{prompt} (y/n): ").strip().lower()
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print("Please enter 'y' or 'n'.")


def classify_ai_system():
    print("=" * 60)
    print("   AI GOVERNANCE RISK CLASSIFIER (EU AI Act + NIST AI RMF)")
    print("=" * 60)

    system_name = input("\nEnter AI System / Use Case Name: ").strip() or "Unnamed AI System"
    owner = input("Enter System Owner / Team: ").strip() or "Unassigned"

    print("\n--- Step 1: Screening for Prohibited Practices (Unacceptable Risk) ---")
    prohibited_questions = [
        "Does the system perform social scoring or exploit user vulnerabilities?",
        "Does it use emotion recognition in the workplace or educational settings?",
        "Does it perform untargeted facial scraping or unauthorized real-time biometric ID?",
    ]
    if any(ask_yes_no(q) for q in prohibited_questions):
        tier = "UNACCEPTABLE RISK (PROHIBITED)"
        controls = [
            "STOP: Do not deploy this system in jurisdictions governed by the EU AI Act.",
            "Escalate immediately to Legal and the AI Governance Council.",
        ]
        print_report(system_name, owner, tier, controls)
        return

    print("\n--- Step 2: Screening for High-Risk Domains ---")
    high_risk_questions = [
        "Is it used for HR/employment (hiring, resume screening, performance evaluation)?",
        "Does it impact access to essential services (credit, insurance, healthcare, benefits)?",
        "Is it a safety component in critical infrastructure or regulated medical devices?",
        "Is it used in education (admissions, grading) or law enforcement/justice?",
    ]
    if any(ask_yes_no(q) for q in high_risk_questions):
        tier = "HIGH RISK"
        controls = [
            "[GOVERN] Obtain formal AI Governance Council & Legal sign-off before launch.",
            "[MAP] Complete full Model Card, data lineage, and Data Privacy Impact Assessment (DPIA).",
            "[MEASURE] Run subgroup bias/fairness evaluations and adversarial red-teaming.",
            "[MANAGE] Enforce mandatory Human-in-the-Loop (HITL) review and a documented kill-switch.",
            "[MANAGE] Enable continuous audit logging, drift monitoring, and quarterly reviews.",
        ]
        print_report(system_name, owner, tier, controls)
        return

    print("\n--- Step 3: Screening for Limited-Risk Transparency Triggers ---")
    limited_risk_questions = [
        "Do end users interact directly with an AI chatbot or autonomous agent?",
        "Does the system generate synthetic content (text, images, audio, video)?",
    ]
    if any(ask_yes_no(q) for q in limited_risk_questions):
        tier = "LIMITED RISK"
        controls = [
            "[GOVERN] Assign a documented business and technical owner.",
            "[MAP] Add clear user-facing AI disclosure notices (and synthetic content labels).",
            "[MEASURE] Test for prompt injection, hallucinations, and PII leakage.",
            "[MANAGE] Maintain basic monitoring and an escalation path for user complaints.",
        ]
        print_report(system_name, owner, tier, controls)
        return

    tier = "MINIMAL RISK"
    controls = [
        "[GOVERN] Log the system in the central AI Inventory.",
        "[MAP] Follow standard data security and privacy hygiene.",
        "[MANAGE] Re-assess if the system's scope or user impact changes.",
    ]
    print_report(system_name, owner, tier, controls)


def print_report(system_name: str, owner: str, tier: str, controls: list[str]):
    print("\n" + "=" * 60)
    print("                 AI GOVERNANCE ASSESSMENT REPORT")
    print("=" * 60)
    print(f"System Name : {system_name}")
    print(f"Owner       : {owner}")
    print(f"Date        : {date.today().isoformat()}")
    print(f"Risk Tier   : {tier}")
    print("\nRequired NIST AI RMF Controls:")
    for item in controls:
        print(f"  - {item}")
    print("=" * 60)


if __name__ == "__main__":
    classify_ai_system()
