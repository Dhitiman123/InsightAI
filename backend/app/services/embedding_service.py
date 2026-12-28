from sentence_transformers import SentenceTransformer
from app.core.config import settings

class EmbeddingService:
    model=SentenceTransformer(settings.EMBEDDING_MODEL)

    @staticmethod
    def embed(text:str)->list[float]:
        embedding=EmbeddingService.model.encode(
            text,
            normalize_embeddings=True
        )
        return embedding.tolist()
    @staticmethod
    def embed_many(texts:list[str])->list[list[str]]:
        embeddings=EmbeddingService.model.encode(
            texts,
            normalize_embeddings=True

        )
        return embeddings.tolist()
