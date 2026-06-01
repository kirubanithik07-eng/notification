from enum import Enum

class UserRole(str, Enum):
    ADMIN = "ADMIN"
    WORKER = "WORKER"
    CLIENT = "CLIENT"

class JobStatus(str, Enum):
    PENDING = "PENDING"
    QUEUED = "QUEUED"
    RUNNING = "RUNNING"
    SUCCESS = "SUCCESS"
    FAILED = "FAILED"
    RETRYING = "RETRYING"
    CANCELLED = "CANCELLED"