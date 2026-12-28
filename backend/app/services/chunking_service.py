from langchain_text_splitters import RecursiveCharacterTextSplitter
from app.schemas.chunk import Chunk
class ChunkingService:
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        separators=[
            "\n\n",
            "\n",
            " ",
            ""
        ]
    )
    @staticmethod
    def chunk_text(
        text:str,
    ):
        pieces=ChunkingService.splitter.split_text(text)
        return[
            Chunk(
                chunk_index=i,
                text=piece
            )
            for i,piece in enumerate(pieces)
        ]