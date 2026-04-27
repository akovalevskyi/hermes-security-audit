# Hermes Advanced Security Audit

A specialized security auditing and hardening framework for the Nous Research Hermes-Agent, designed to bring enterprise-grade isolation and protection to the Hermes ecosystem.

## Overview
This repository provides the tools and scripts necessary to audit and harden a Hermes-Agent installation, specifically targeting high-stakes production environments. It aligns Hermes' security posture with the "Security Score 100" standards developed for OpenClaw.

## Features
- **OS-Level Isolation (Bubblewrap):** Audits for the presence of `bwrap` and required `CAP_SYS_ADMIN` privileges.
- **SSRF Protection:** Verifies that network requests are routed through a security guard to block private IP and cloud metadata ranges.
- **Real-time Redaction:** Active validation of output redactors to prevent secret leakage (API keys, tokens).
- **Tirith fail-closed:** Ensures the terminal injection scanner is configured to block execution on failure.
- **Docker Hardening:** Checks for AppArmor profiles, Init processes, PIDs limits, and resource constraints (CPU/Memory).
- **Non-Root Execution:** Confirms that agent processes run under a restricted `hermes` user.

## Core Components
- \`hermes_audit.py\`: The main auditing engine.
- \`setup/\`: Hardening scripts (wrappers for bash, curl, cat, grep).
- \`skill/\`: Skill definition for Hermes to perform self-audits.

## Installation
1. Clone this repository to your VPS host.
2. Ensure you have Docker and Python 3 installed.
3. Run the audit:
   \`\`\`bash
   python3 hermes_audit.py
   \`\`\`

## Security Checks Overview (20+ Parameters)

| Category | Check | Rationale |
|---|---|---|
| **Infrastructure** | SSH Port (2244) | Standard hardened host requirement. |
| **Sandboxing** | Bubblewrap (bwrap) | Multi-layered execution isolation. |
| **Network** | SSRF Guard | Prevents internal network reconnaissance. |
| **Intelligence** | Tirith Scan | Protection against malicious prompt/terminal injection. |
| **Compliance** | Redaction | Automated masking of SK and GHP tokens. |
| **Resources** | PIDs Limit | Protection against fork-bomb attacks. |

---
*Last Updated: April 27, 2026*
