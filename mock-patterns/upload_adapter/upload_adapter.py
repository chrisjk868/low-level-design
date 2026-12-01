from abc import ABC, abstractmethod
from dataclasses import dataclass, replace
from enum import Enum
import time

class UploadStatus(Enum):
    PENDING = "PENDING"; UPLOADED = "UPLOADED"; FAILED = "FAILED"

@dataclass(frozen=True)
class UploadRequest:
    ownerId: str; uploadId: str; contentType: str; size: int; expireTime: int

@dataclass(frozen=True)
class UploadTarget:
    url: str

@dataclass(frozen=True)
class UploadInfo:
    status: UploadStatus; size: int

@dataclass(frozen=True)
class UploadRecord:
    ownerId: str; uploadId: str; provider: str; key: str
    size: int; expirationTime: float
    status: UploadStatus = UploadStatus.PENDING
    version: int = 0

class UploadProvider(ABC):
    @abstractmethod
    def createUploadTarget(self, request, key) -> UploadTarget: ...
    @abstractmethod
    def checkUpload(self, key) -> UploadInfo: ...

class FakeProvider(UploadProvider):          # S3/GCS/Azure: same shape, blackboxed
    def __init__(self): self.files = {}
    def createUploadTarget(self, request, key):
        return UploadTarget(f"https://fake/{key}?sig=...")
    def checkUpload(self, key):
        if key in self.files:
            return UploadInfo(UploadStatus.UPLOADED, self.files[key])
        return UploadInfo(UploadStatus.PENDING, 0)

class UploadRepo:
    def __init__(self): self.records = {}
    def storeUpload(self, record): self.records[record.uploadId] = record
    def checkUpload(self, ownerId, uploadId):
        r = self.records.get(uploadId)
        return r if r and r.ownerId == ownerId else None
    def updateUpload(self, record, expectedVersion):
        if self.records[record.uploadId].version != expectedVersion:
            return False
        self.records[record.uploadId] = replace(record, version=expectedVersion + 1)
        return True

class UploadService:
    def __init__(self, defaultProvider, providers, repo):
        self.defaultProvider, self.providers, self.repo = defaultProvider, providers, repo

    def createUploadTarget(self, request, provider=None):
        name = provider or self.defaultProvider
        if name not in self.providers:
            raise ValueError("unsupported provider")
        key = f"{request.ownerId}/{request.uploadId}"
        target = self.providers[name].createUploadTarget(request, key)
        self.repo.storeUpload(UploadRecord(request.ownerId, request.uploadId, name, key,
                                           request.size, time.time() + request.expireTime))
        return target

    def acknowledgeUpload(self, ownerId, uploadId):
        record = self.repo.checkUpload(ownerId, uploadId)
        if not record:
            raise KeyError("not found")
        if record.status != UploadStatus.PENDING:                    # 1. idempotent
            return UploadInfo(record.status, record.size)

        info = self.providers[record.provider].checkUpload(record.key)   # 2. verify

        if info.status == UploadStatus.UPLOADED:                     # 3. decide
            new = UploadStatus.UPLOADED if info.size == record.size else UploadStatus.FAILED
        elif time.time() > record.expirationTime:
            new = UploadStatus.FAILED
        else:
            return UploadInfo(UploadStatus.PENDING, 0)

        updated = replace(record, status=new)                        # 4. conditional save
        if not self.repo.updateUpload(updated, record.version):
            updated = self.repo.records[uploadId]
        return UploadInfo(updated.status, updated.size)