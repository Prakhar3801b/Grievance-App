from app.core.queue import QueueJob, dispatch_queue


class SyncService:
    def enqueue_for_dispatch(self, complaint_id: int) -> None:
        dispatch_queue.push(QueueJob(complaint_id=complaint_id, stage="registered"))
