from uuid import uuid4

from qdrant_client.models import (
    Distance,
    PointStruct,
    VectorParams,
    Filter,
    FieldCondition,
    MatchValue,
)

from app.core.config import settings
from app.core.qdrant import client


class VectorService:

    @staticmethod
    def create_collection():

        if client.collection_exists(settings.QDRANT_COLLECTION):
            return

        client.create_collection(
            collection_name=settings.QDRANT_COLLECTION,
            vectors_config=VectorParams(
                size=384,
                distance=Distance.COSINE,
            ),
        )

    @staticmethod
    def store_chunk(
        *,
        document_id: int,
        owner_id: int,
        filename: str,
        chunk_index: int,
        text: str,
        embedding: list[float],
    ):

        client.upsert(
            collection_name=settings.QDRANT_COLLECTION,
            points=[
                PointStruct(
                    id=str(uuid4()),
                    vector=embedding,
                    payload={
                        "document_id": document_id,
                        "owner_id": owner_id,
                        "filename": filename,
                        "chunk_index": chunk_index,
                        "text": text,
                    },
                )
            ],
        )
    @staticmethod
    def search(
        *,
        owner_id:int,
        query_embedding:list[float],
        limit : int=5
    ):
        results=client.query_points(
            collection_name=settings.QDRANT_COLLECTION,
            query=query_embedding,
            query_filter=Filter(
                must=[
                    FieldCondition(
                        key="owner_id",
                        match=MatchValue(value=owner_id),
                    )
                ]
            ),

            limit=limit,
        )
        return results.points
        