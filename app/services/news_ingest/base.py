from abc import ABC, abstractmethod

class NewsProvider(ABC):
    name: str

    @abstractmethod
    async def fetch(self, query: str | None = None, limit: int = 20) -> list[dict]:
        raise NotImplementedError
