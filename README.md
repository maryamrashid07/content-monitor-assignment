# Content Monitoring & Flagging System

A simplified backend system built with Django and Django REST Framework (DRF) that ingests external content, identifies keyword-based matches, and supports a human review workflow with suppression rules.

## Setup Instructions

This project requires Python 3. 

1. **Clone the repository and navigate into the directory:**
   ```bash
   git clone <your-repo-link-here>
   cd content_monitor_assignment

## API Usage & Examples

**1. Create a Keyword**
Invoke-RestMethod http://127.0.0.1:8000/keywords/ -Method Post -Body '{"name": "django"}' -ContentType "application/json"

**2. Trigger a Scan**
Invoke-RestMethod http://127.0.0.1:8000/scan/ -Method Post

**3. List Generated Flags**
Invoke-RestMethod http://127.0.0.1:8000/flags/ -Method Get

## Architectural Decisions
* **Data Source:** I used a mock JSON dataset for deterministic testing.
* **Separation of Concerns:** Business logic is isolated in services.py.
* **Suppression Logic:** Flags marked irrelevant stay suppressed unless last_updated changes.