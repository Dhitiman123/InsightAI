from sqlalchemy.orm import Session

from app.services.embedding_service import EmbeddingService
from app.services.vector_service import VectorService
from app.services.prompt_service import PromptService
from app.services.llm_service import LLMService


class SearchService:

    @staticmethod
    def search(
        query: str,
        owner_id: int,
    ):

        embedding = EmbeddingService.embed(query)

        results = VectorService.search(
            owner_id=owner_id,
            query_embedding=embedding,
        )
        context = "\n\n".join(
            point.payload["text"]
            or point in results
        )

        prompt = PromptService.build_prompt(
            question,
            context,
        )

        answer = LLMService.generate(prompt)

        return answer
    @staticmethod
    def chat(db:Session,owner_id:int,question:str):
        query_embedding = EmbeddingService.embed(question)
        search_results = VectorService.search(
            owner_id=owner_id,
            query_embedding=query_embedding,
            limit=5,
        )

        if not search_results:
            return "I couldn't find any relevant information in the uploaded documents."

        context = "\n\n".join(
            result.payload["text"]
            for result in search_results
        )

        prompt = PromptService.build_prompt(
            question=question,
            context=context,
        )

        answer = LLMService.generate(prompt)

        return answer