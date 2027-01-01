import json, logging, sys, time, uuid
from fastapi import Request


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
    request.state.log_fields = {}  # later: model, tokens
    start = time.perf_counter()  # clock that never jumps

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
    except Exception:
        log.exception("unhandled error", extra={"fields": fields(500)})
        raise

    response.headers["X-Request-ID"] = rid
    log.info("request", extra={"fields": fields(response.status_code)})
    return response
