# CARELINK — Smart Assisted-Living Streamlit Prototype

CARELINK is a university-project mock application for an intelligent IoT-based assisted-living and elderly healthcare ecosystem. It includes a staff-facing command centre, resident profiles, example health monitoring, medication logs, safety alerts, dementia-friendly support, an IoT device registry, care-team coordination, reports and a proposed system architecture.

> **Important:** This repository is an educational UI prototype. All resident names, records, medication labels, alerts and readings are fictional. It is not a medical device, does not diagnose or recommend treatment, and must not be used for real clinical decisions or emergency response. Do not enter real patient information.

## Features

- **Command centre:** facility overview, alert queue, medication tasks and recent device events.
- **Resident profiles:** clinical and personal-care information, preferences and routines.
- **Health monitoring:** sample vital-sign display and manual demo-reading entry.
- **Medication management:** fictional schedule and administration-status logging.
- **Safety and emergency alerts:** simulate fall, SOS, doorway, inactivity and device alerts; acknowledge and resolve them.
- **Dementia-friendly care:** simple orientation-screen preview, personalised routines, preferences and caregiver observations.
- **IoT device management:** example device registry and sensor-event log.
- **Care team and tasks:** illustrative staff roster and care-task list.
- **Reports:** demo charts and downloadable alert log.
- **System architecture:** proposed end-to-end technology stack and production considerations.

## Run locally

Requires Python 3.10 or later.

```bash
# 1. Create and activate a virtual environment
python -m venv .venv

# macOS / Linux
source .venv/bin/activate

# Windows PowerShell
.venv\Scripts\Activate.ps1

# 2. Install dependencies
pip install -r requirements.txt

# 3. Start the app
streamlit run app.py
```

Streamlit will print a local URL, usually `http://localhost:8501`.

## Deploy with Streamlit Community Cloud

1. Create a GitHub repository, for example `carelink-assisted-living`.
2. Upload `app.py`, `requirements.txt`, and `README.md` to the repository root.
3. Open Streamlit Community Cloud and connect your GitHub account.
4. Choose the repository and branch.
5. Set the main file path to `app.py`.
6. Deploy.

## Suggested next-stage architecture

The current app is a front-end prototype with session-state demo data. It does **not** connect to physical sensors, Fitbit, a live database, SMS, or real push notifications.

A production-oriented architecture could be:

```text
Wearables / ESP32 sensors / medical devices
                  |
          Local IoT gateway
        (buffer + local rules)
                  |
          MQTT over TLS
                  |
       Python backend (FastAPI)
                  |
       Event processing service
          /             \
    PostgreSQL       Alert service
          \             /
            Web application
        (staff / resident / family)
                  |
     Push / SMS / on-site notifications
```

### Potential integrations

- **ESP32:** prototype motion, door, temperature or humidity sensing using appropriate sensors.
- **MQTT:** device-to-gateway messaging; use authenticated connections and TLS.
- **FastAPI:** backend API for residents, devices, observations, medication logs and alerts.
- **PostgreSQL:** persistent relational storage and audit history.
- **Wearables:** integrations depend on the device vendor's current API, account authorisation, supported data types and terms. Do not assume all Fitbit data is available.
- **Notifications:** integrate an approved push/SMS provider after designing acknowledgement, escalation and outage behaviour.

## Dementia-friendly design principles

- Personalise routines and prompts rather than expecting residents to learn a complex app.
- Use large text, familiar visual cues, plain language and a small number of choices.
- Make orientation aids supportive, not corrective or confrontational.
- Use consent-based, proportionate monitoring; avoid covert surveillance.
- Use alerts to bring a caregiver's attention to an event, not to label or diagnose a resident.
- Keep human care, choice, dignity and accessibility central.

## Before any real-world deployment

A real assisted-living system would need clinical and human-factors validation, privacy and legal review, informed consent and appropriate representative processes, secure authentication and access controls, encryption, audit trails, retention policies, backup power, network-outage handling, device security, false-alarm testing, staff training and documented emergency procedures. Critical alarms must not depend solely on a cloud service or this Streamlit prototype.
