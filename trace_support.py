
"""Provided Cloud Trace writer. Learners instrument the application, not this file."""

from contextlib import contextmanager
from functools import lru_cache
import secrets
import time

from google.cloud import trace_v2
from google.protobuf.timestamp_pb2 import Timestamp


@lru_cache(maxsize=1)
def _client():
    return trace_v2.TraceServiceClient()


def _timestamp(nanoseconds):
    value = Timestamp()
    value.FromNanoseconds(nanoseconds)
    return value


class RequestTrace:
    def __init__(self, project_id):
        self.project_id = project_id
        self.trace_id = secrets.token_hex(16)
        self.root_span_id = secrets.token_hex(8)
        self.request_start_ns = time.time_ns()
        self.spans = []

    def _make_span(self, name, span_id, start_ns, end_ns, parent_span_id=""):
        return trace_v2.Span(
            name=(
                f"projects/{self.project_id}/traces/"
                f"{self.trace_id}/spans/{span_id}"
            ),
            span_id=span_id,
            parent_span_id=parent_span_id,
            display_name=trace_v2.TruncatableString(value=name),
            start_time=_timestamp(start_ns),
            end_time=_timestamp(end_ns),
        )

    @contextmanager
    def span(self, name):
        span_id = secrets.token_hex(8)
        start_ns = time.time_ns()
        try:
            yield
        finally:
            self.spans.append(
                self._make_span(
                    name,
                    span_id,
                    start_ns,
                    time.time_ns(),
                    self.root_span_id,
                )
            )

    def export(self, root_name="POST /assess [lab]"):
        """Write the request span and all recorded child spans to Cloud Trace."""
        self.spans.append(
            self._make_span(
                root_name,
                self.root_span_id,
                self.request_start_ns,
                time.time_ns(),
            )
        )
        _client().batch_write_spans(
            name=f"projects/{self.project_id}",
            spans=self.spans,
            retry=None,
            timeout=5.0,
        )
