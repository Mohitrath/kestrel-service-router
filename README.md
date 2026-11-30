# Kestrel Home service desk
Private evaluator edition • Variant B

## Run the service
Extract the repository. From the directory containing this README, run:

    python app.py

Use Python 3.10 or newer (use `python3` on systems where that launches Python 3). Open http://127.0.0.1:8000. The fitted model is included. Serving needs only the Python standard library, no downloads, credentials or network service. Ctrl+C stops it.

## Try one record
Enter “I paid yesterday. My new fan still needs installation.” in the screen, or run:

    curl -H "Content-Type: application/json" -d '{"request_text":"I paid yesterday. My new fan still needs installation."}' http://127.0.0.1:8000/route

Expect Installs & Demo, a direct-route suggestion, and an explanation about the installation and payment. POST /route accepts one JSON object. request_text is required. channel, warranty_status and product_family are optional. The endpoint ignores extra fields. The response contains team, review, and reasons. An invalid record gets HTTP 400. A review flag means ask the customer for clarification before dispatch. The batch contract requires a team even on those rows.

## Reproduce the results
The shipped predictions.csv is at repository root. The sample order and all seven current names are preserved. For retraining only, use Python 3.12 in a virtual environment:

    python -m pip install -r requirements-train.txt
    python build.py /path/to/private/exports

Supply train.csv, resolution_log.csv, test_unlabelled.csv and sample_submission.csv. UUID-prefixed originals are also accepted. The script verifies one-to-one joins, cutoff eligibility and submission IDs, then regenerates model.json, metrics.json and predictions.csv beside itself. Only use approved private storage. To check the packaged batch and service together, start the app and run:

    python verify.py /path/to/test_unlabelled.csv

## Handoff
Read MEMO.pdf for the decision, EVIDENCE.md for the experiment and costs, FORM.md for the form responses, and watch Walkthrough.mp4. Keep the full repository, Git history, memo, metrics and request-level predictions private under policy §10. The separately marked public demo uses an illustrative model and invented examples. Do not push this private repository to a public remote. The public-repository and request-level CSV requirements together need a written exception or private evaluator access.

## Operational limits
This localhost demo has no queue write access. It does not book visits, authenticate staff, or persist case text. Review is an employee action. A shared deployment needs access controls, an operational owner and measured review capacity.
