"""
🟡 PUERTO DE SALIDA - Broker de Mensajería
Interfaz abstracta que define cómo el dominio envía mensajes/eventos.
La implementación concreta (RabbitMQ, Kafka, etc.) va en infraestructura.
"""
from abc import ABC, abstractmethod


class MessageBrokerPort(ABC):
    """Puerto (interfaz) para el envío de mensajes a un broker."""

    @abstractmethod
    async def publicar_mensaje(self, mensaje: str) -> None:
        """Publica un mensaje en el broker de mensajería."""
        ...
