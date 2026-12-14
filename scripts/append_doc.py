import json
import os
import sys
from datetime import datetime, timezone
from google.oauth2 import service_account
from googleapiclient.discovery import build

SCOPES = ["https://googleapis.com"]


def main():
    raw_creds = os.environ.get("GOOGLE_SERVICE_ACCOUNT_JSON", "").strip()
    doc_id = os.environ.get("GOOGLE_DOC_ID", "").strip()
    domain_url = os.environ.get("NEW_DOMAIN", "").strip()

    if not raw_creds or not doc_id or not domain_url:
        print("Error: Missing required environment variables.", file=sys.stderr)
        sys.exit(1)

    creds_info = json.loads(raw_creds)
    creds = service_account.Credentials.from_service_account_info(
        creds_info, scopes=SCOPES
    )
    service = build("docs", "v1", credentials=creds)

    # Get the current end index of the Google Doc
    doc = service.documents().get(documentId=doc_id).execute()
    body_content = doc.get("body", {}).get("content", [])
    end_index = body_content[-1].get("endIndex", 1) - 1 if body_content else 1

    timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    entry = f"\n{timestamp} — {domain_url}"

    requests = [
        {
            "insertText": {
                "location": {"index": max(1, end_index)},
                "text": entry,
            }
        }
    ]

    service.documents().batchUpdate(
        documentId=doc_id, body={"requests": requests}
    ).execute()

    print(f"Successfully appended to Google Doc: {entry.strip()}")


if __name__ == "__main__":
    main()
