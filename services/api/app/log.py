import json, logging, sys, time, uuid
from fastapi import Request
from prometheus_client import Histogram

LATENCY = Histogram(
    "api_request_seconds",
    "Request latency",
    ["method", "path", "status"],
    buckets=(0.005, 0.025, 0.1, 0.25, 0.5, 1, 2.5, 5, 10),
)


class JsonFormatter(logging.Formatter):
    def format(self, record):
        out = {
            "ts": self.formatTime(record),
            "level": record.levelname,
            "msg": record.getMessage(),
        }
        out.update(getattr(record, "fields", {}))
        if record.exc_info:
            out["exc"] = self.formatException(record.exc_info)
        return json.dumps(out)


handler = logging.StreamHandler(sys.stdout)
handler.setFormatter(JsonFormatter())
log = logging.getLogger("aca_api")
log.addHandler(handler)
log.setLevel(logging.INFO)
log.propagate = False


async def log_requests(request: Request, call_next):
    rid = request.headers.get("X-Request-ID") or uuid.uuid4().hex
    request.state.log_fields = {}
    start = time.perf_counter()

    def fields(status: int) -> dict:
        return {
            "request_id": rid,
            "method": request.method,
            "path": request.url.path,
            "status": status,
            "latency_ms": round((time.perf_counter() - start) * 1000, 1),
            **request.state.log_fields,
        }

    try:
        response = await call_next(request)
        if not request.url.path.startswith(("/health", "/metrics")):
            route = request.scope.get("route")
            path = route.path if route else "unmatched"  # bounded label values
            LATENCY.labels(request.method, path, response.status_code).observe(
                time.perf_counter() - start
            )
    except Exception:
        log.exception("unhandled error", extra={"fields": fields(500)})
        raise

    response.headers["X-Request-ID"] = rid
    log.info("request", extra={"fields": fields(response.status_code)})
    return response
