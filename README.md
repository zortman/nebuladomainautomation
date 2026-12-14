# Automated Nebula Subdomain Generator

Automatically deploys random `nebula-<hex>.wasmer.app` apps via GitHub Actions and logs each generated URL to a Google Doc.

## Required GitHub Repository Secrets
Add these under **Settings → Secrets and variables → Actions**:

1. `WASMER_TOKEN` — API token from your Wasmer account settings.
2. `WASMER_OWNER` — Your Wasmer username or organization name.
3. `GOOGLE_DOC_ID` — The document ID from `https://google.com<GOOGLE_DOC_ID>/edit`.
4. `GOOGLE_SERVICE_ACCOUNT_JSON` — Full JSON key contents for a Google Cloud Service Account with the **Google Docs API** enabled (remember to share your Google Doc with the service account's `client_email` as **Editor**).

## Switching Back After Testing
In `.github/workflows/nebula-subdomain.yml`, change:
```yaml
- cron: "* * * * *"
```
back to every 3 hours:
```yaml
- cron: "0 */3 * * *"
```
