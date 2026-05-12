from collections import deque
from dataclasses import dataclass


@dataclass
class QueueJob:
    complaint_id: int
    stage: str


class ComplaintDispatchQueue:
    def __init__(self) -> None:
        self._queue: deque[QueueJob] = deque()

    def push(self, job: QueueJob) -> None:
        self._queue.append(job)

    def pop(self) -> QueueJob | None:
        if not self._queue:
            return None
        return self._queue.popleft()

    def size(self) -> int:
        return len(self._queue)


dispatch_queue = ComplaintDispatchQueue()
