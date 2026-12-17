"""usage.report: the app gets running token totals for the current task."""

import asyncio
from types import SimpleNamespace

from freefall.server.dispatch import SessionBrain


def test_usage_report_sends_running_totals_and_skips_turns_without_counts():
    sent = []

    async def emit(kind, **data):
        sent.append((kind, data))

    b = object.__new__(SessionBrain)  # only on_usage is under test
    b.executor = SimpleNamespace(s=SimpleNamespace(emit=emit))

    async def turns():
        await b.on_usage(None, None)  # provider gave no counts: nothing sent
        await b.on_usage(1200, 80)
        await b.on_usage(900, None)

    asyncio.run(turns())
    assert sent == [
        ("usage.report", {"input_tokens": 1200, "output_tokens": 80}),
        ("usage.report", {"input_tokens": 2100, "output_tokens": 80}),
    ]
