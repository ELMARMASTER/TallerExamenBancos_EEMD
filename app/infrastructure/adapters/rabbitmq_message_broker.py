"""
🔴 ADAPTADOR DE SALIDA - Broker RabbitMQ
Implementación concreta del puerto MessageBrokerPort usando aio_pika + RabbitMQ.
"""
import aio_pika

from app.domain.ports.message_broker_port import MessageBrokerPort
from app.infrastructure.config import RABBIT_URL, RABBIT_QUEUE


class RabbitMQMessageBroker(MessageBrokerPort):
    """Adaptador que implementa el puerto de mensajería usando RabbitMQ."""

    async def publicar_mensaje(self, mensaje: str) -> None:
        """Publica un mensaje en la cola de RabbitMQ."""
        try:
            connection = await aio_pika.connect_robust(RABBIT_URL)
            async with connection:
                channel = await connection.channel()
                await channel.declare_queue(RABBIT_QUEUE, durable=True)
                await channel.default_exchange.publish(
                    aio_pika.Message(body=mensaje.encode()),
                    routing_key=RABBIT_QUEUE,
                )
        except Exception as e:
            print(f"Error conectando a RabbitMQ: {e}")
