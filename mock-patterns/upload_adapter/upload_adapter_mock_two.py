import time
from abc import ABC, abstractmethod
from dataclasses import dataclass, replace
from enum import Enum

class UploadStatus(Enum):
    PENDING = 0
    DONE = 1
    FAILED = 2

@dataclass(frozen=True)
class UploadTarget:
    url: str

@dataclass(frozen=True)
class UploadRequest:
    uploadId: str
    fileName: str
    fileType: str
    size: int
    expireTime: int
    
@dataclass(frozen=True)
class UploadRecord:
    uploadId: str
    key: str
    provider: str
    fileName: str
    fileType: str
    size: int
    status: UploadStatus
    expireTime: int

@dataclass(frozen=True)
class UploadInfo:
    size: int
    status: UploadStatus
    
class UploadProvider(ABC):
    @abstractmethod
    def createUploadTarget(request: UploadRequest) -> UploadInfo:
        pass
    
    @abstractmethod
    def checkUploaded(key: str) -> bool:
        pass
    
class AwsProvider(UploadProvider):
    def createUploadTarget(request: UploadRequest) -> UploadInfo:
        pass

    def checkUploaded(key: str) -> bool:
        pass
    
class GcpProvider(UploadProvider):
    def createUploadTarget(request: UploadRequest) -> UploadInfo:
        pass

    def checkUploaded(key: str) -> bool:
        pass
    
class AzureProvider(UploadProvider):
    def createUploadTarget(request: UploadRequest) -> UploadInfo:
        pass

    def checkUploaded(key: str) -> bool:
        pass

class UploadService:
    def __init__(self, providers, repo, default='aws'):
        self.__default = default
        self.__providers = providers
        self.__repo = repo

    def createUploadTarget(self, request: UploadRequest, provider=None) -> UploadTarget:
        provider = provider if provider else self.default
        target = self.providers[provider].createUploadTarget(request)
        key = f'{request.uploadId}\{time.time}'
        record = UploadRecord(
            request.uploadId,
            provider,
            key,
            request.fileName,
            request.fileType,
            request.size,
            UploadStatus.PENDING,
            request.expireTime,
        )
        self.repo.saveRecord(request.uploadId, record)
        return target
        
    def acknowledgeUpload(self, uploadId: str) -> UploadInfo:
        # Check if status is not pending to ensure idempotence
        record = self.repo.getRecord(uploadId)
        if not record:
            raise KeyError('Record not found') 
        if record.status != UploadStatus.PENDING:
            return UploadInfo(record.status, record.size)
        
        # Check with provider if file is actually uploaded
        updated_record = None
        provider_record = self.providers[record.provider].checkUploaded(record.key)
        if provider_record.status == UploadStatus.DONE:
            if provider_record.size != record.size:
                updated_record = replace(record, status=UploadStatus.FAILED)
            else:
                updated_record = replace(record, status=UploadStatus.DONE)
        elif provider_record.status == UploadStatus.FAILED:
            updated_record = replace(record, status=UploadStatus.FAILED)
            
        # Race condition if 2 acks come in return the one that wins
        self.repo.updateRecord(uploadId, updated_record)
        return UploadInfo(updated_record.status, updated_record.size)

class UploadRepo:
    def __init__(self):
        self.__records = dict()

    def getRecord(self, uploadId: str) -> UploadRecord:
        if uploadId not in self.records:
            raise KeyError('Record not found')
        return self.records[uploadId]

    def saveRecord(self, uploadId: str, record: UploadRecord) -> None:
        self.records[uploadId] = record

    def updateRecord(self, uploadId: str, record: UploadRecord) -> bool:
        pass
    
# Things to note
# Remember 'key' and 'provider' field for UploadRecord
# Remember to declare private field for repo in UploadRepo
# Remember to declare private for all fields in UploadService
# Don't need to write all providers down just provide one

