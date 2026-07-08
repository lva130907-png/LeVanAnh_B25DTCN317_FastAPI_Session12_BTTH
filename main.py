from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session

import models

from database import Base, engine, get_db
from schemas import (
    CreateDocumentRequest,
    CreateDocumentResponse,
    GetAllDocumentResponse,
    DeleteDocumentResponse
)
from document_service import (
    create_document_service,
    get_all_document_service,
    delete_document_service
)

Base.metadata.create_all(bind=engine)

app = FastAPI()


# Thêm tài liệu
@app.post(
    "/documents",
    response_model=CreateDocumentResponse,
    status_code=status.HTTP_201_CREATED
)
def create_document(
    new_document: CreateDocumentRequest,
    db: Session = Depends(get_db)
):

    document = create_document_service(
        new_document=new_document,
        db=db
    )

    return {
        "message": "Thêm tài liệu thành công",
        "data": document
    }


# Lấy danh sách tài liệu
@app.get(
    "/documents",
    response_model=GetAllDocumentResponse,
    status_code=status.HTTP_200_OK
)
def get_all_documents(
    db: Session = Depends(get_db)
):

    documents = get_all_document_service(db=db)

    return {
        "message": "Lấy danh sách thành công",
        "data": documents
    }


# Xóa tài liệu
@app.delete(
    "/documents/{document_id}",
    response_model=DeleteDocumentResponse,
    status_code=status.HTTP_200_OK
)
def delete_document(
    document_id: int,
    db: Session = Depends(get_db)
):

    document = delete_document_service(
        document_id=document_id,
        db=db
    )

    if not document:
        raise HTTPException(
            status_code=404,
            detail="Không tìm thấy tài liệu"
        )

    return {
        "message": "Xóa tài liệu thành công",
        "data": document
    }