"""
🔴 ADAPTADOR DE ENTRADA - Consumidor de RabbitMQ
Escucha mensajes de la cola de RabbitMQ y los procesa (resúmenes de apertura, depósitos, retiros, etc.)
"""
import pika
import sys
import os

from app.infrastructure.config import RABBIT_QUEUE


def main():
    credentials = pika.PlainCredentials('admin', 'password123')

    connection = pika.BlockingConnection(
        pika.ConnectionParameters(
            host='127.0.0.1',
            port=5672,
            credentials=credentials,
        )
    )
    channel = connection.channel()

    channel.queue_declare(queue=RABBIT_QUEUE, durable=True)

    def callback(ch, method, properties, body):
        mensaje = body.decode()
        print(f"\n [x] Mensaje recibido:\n{mensaje}\n")
        # Guardar en el archivo de texto
        with open("movimientos_bancarios.txt", "a") as f:
            f.write(mensaje + "\n\n")

    channel.basic_consume(
        queue=RABBIT_QUEUE,
        on_message_callback=callback,
        auto_ack=True,
    )

    print(' [*] Esperando mensajes bancarios. Presione CTRL+C para salir')
    channel.start_consuming()


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print('Interrumpido por el usuario')
        try:
            sys.exit(0)
        except SystemExit:
            os._exit(0)