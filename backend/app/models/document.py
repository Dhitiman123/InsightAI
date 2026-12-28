from datetime import datetime,UTC

from sqlalchemy import DateTime,ForeignKey,Integer,String
from sqlalchemy.orm import Mapped,mapped_column,relationship

from app.db.base import Base

class Document(Base):
    __tablename__ ="documents"

    id:Mapped[int]=mapped_column(Integer,primary_key=True,index=True)
    filename:Mapped[str]=mapped_column(String(255))
    storage_path: Mapped[str] = mapped_column(String(500))

    file_type: Mapped[str] = mapped_column(String(20))

    uploaded_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=lambda:datetime.now(UTC),
    )

    owner_id: Mapped[int] = mapped_column(
        ForeignKey("users.id")
    )

    owner = relationship("User", back_populates="documents")

