from pydantic import BaseModel, ConfigDict


class CreateDocumentRequest(BaseModel):
    title: str
    subject: str
    document_type: str
    file_url: str


class DocumentResponse(BaseModel):
    id: int
    title: str
    subject: str
    document_type: str
    file_url: str

    model_config = ConfigDict(from_attributes=True)


class CreateDocumentResponse(BaseModel):
    message: str
    data: DocumentResponse


class GetAllDocumentResponse(BaseModel):
    message: str
    data: list[DocumentResponse]


class DeleteDocumentResponse(BaseModel):
    message: str
    data: DocumentResponse