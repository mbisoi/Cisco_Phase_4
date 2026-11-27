# FastAPI Logging with Trace IDs

This app creates a unique trace ID for each HTTP request, includes it in every application log record, and returns it in the `X-Trace-ID` response header and JSON body.

From `phase4`:

```bash
python -m pip install -r logging_trace_id/requirements.txt
uvicorn logging_trace_id.main:app --reload
```

Try `/employees/101`, `/employees/404`, `/employees/500`, and `/employees/999` to see success, not-found, query-error, and service-unavailable paths. Logs are written to `logging_trace_id/logs/application.log` with rotation.
