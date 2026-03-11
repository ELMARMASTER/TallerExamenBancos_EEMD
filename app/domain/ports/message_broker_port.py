from abc import ABC, abstractmethod


class MessageBrokerPort(ABC):

    @abstractmethod
    async def publicar_mensaje(self, mensaje: str) -> None:
        ...
