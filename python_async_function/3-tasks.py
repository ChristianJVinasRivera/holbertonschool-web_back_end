#!/usr/bin/env python3
"""Schedule an asynchronous random delay as a task."""
import asyncio

wait_random = __import__("0-basic_async_syntax").wait_random


def task_wait_random(max_delay: int) -> asyncio.Task:
    """Return the scheduled random delay task."""
    return asyncio.create_task(wait_random(max_delay))
