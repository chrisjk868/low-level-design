import time
from enum import Enum
from abc import abc, abstractmethod
from dataclasses import dataclass, replace

class Status(Enum):
    PENDING = 1
    DONE = 2
    FAILED = 3

@dataclass(frozen=True)
class UploadRequest:
    ownerId: str
    uploadId: str
    contentType: str
    size: int
    expireTime: int

@dataclass(frozen=True)
class UploadTarget:
    url: str

@dataclass(frozen=True)
class UploadRecord:
    ownerId: str
    uploadId: str
    provider: str
    key: str
    size: int
    status: Status
    version: int
    expireTime: int

@dataclass(frozen=True)
class UploadInfo:
    status: Status
    size: int

class UploadService:
    def __init__(self):
        return
    
class UploadRepo:
    def __init__(self):
        self.records = {}
    
    def storeUpload(self, record: UploadRecord):
        self.records[record.uploadId] = record
    
    def checkUpload(self, uploadId: str):
        record = self.records.get(uploadId, None)
        return record
    
    def updateUpload(self, uploadId: str, record: UploadRecord, expectedVersion: int) -> bool:
        if expectedVersion != self.records[uploadId].version:
            return False
        self.records[uploadId] = record
        self.records[uploadId].version += 1
        return True
        

class UploadService:
    def __init__(self, providers: dict, repo: UploadRepo, default="aws"):
        self.repo = repo
        self.providers = providers
        self.default = default
    
    def createUploadTarget(self, request: UploadRequest, provider=None):
        # Create UploadTarget
        # Save UploadRecord to UploadRepo
        provider = self.default if not provider else provider
        key = f'{request.ownerId}/{request.uploadId}'
        target = self.providers[provider].createUploadTarget(request)
        self.repo.storeUpload(request, key, provider)
        return target
    
    def acknowledgeUpload(self, ownerId: str, uploadId: str):
        # 1. Check our own Repo first for upload status
        record = self.repo.checkUpload(ownerId, uploadId)
        if not record.key:
            raise KeyError("Record not found")
        if record.status != Status.PENDING:
            return UploadInfo(record.status, record.size)
        
        # 2. Check with provider
        new_status = None
        info = self.provider.checkUpload(record.key)
        if info.status == Status.DONE:
            # If record upload is done on provider
            new_status = Status.DONE if record.size == info.size else Status.FAILED
        elif time.time() > record.expireTime:
            # If record upload is past expiration
            new_status = Status.FAILED
        else:
            return UploadInfo(Status.PENDING, 0)
        
        # 3. Update new status to UpdateRepo
        updated = replace(record, status=new_status)
        if not self.repo.updateRecord(uploadId): # Race Condition
            new_record = self.repo.checkUpload(ownerId, uploadId)
            return UploadInfo(new_record.status, new_record.size)
        return UploadInfo(updated.status, updated.size)


class UploadProvider(abc):
    @abstractmethod
    def createUpload(request: UploadRequest): pass
    @abstractmethod
    def checkUploadTarget(key: str) -> UploadInfo: pass

class AwsProvider(abc):
    def checkUploadTarget(request: UploadRequest): pass
    def checkUpload(key: str) -> UploadInfo: pass

class AzureProvider(abc):
    def checkUploadTarget(request: UploadRequest): pass
    def checkUpload(key: str) -> UploadInfo: pass

class GcpProvider(abc):
    def createUpload(request: UploadRequest): pass
    def checkUpload(key: str) -> UploadInfo: pass
