import database
from sqlalchemy import Column, Integer, String


class DocumentModel(database.Base):
    __tablename__ = "documents"

    id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String(100), nullable=False)
    subject = Column(String(100), nullable=False)
    document_type = Column(String(100), nullable=False)
    file_url = Column(String(255), nullable=False)