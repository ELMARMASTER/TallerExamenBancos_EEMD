# Sistema bancario con arquitectura hexagonal y RabbitMQ

Examen de Taller de Desarrollo (UNACH). API en **FastAPI** para abrir cuentas bancarias (titular, tipo y saldo) que publica cada movimiento en **RabbitMQ**. Un consumidor registra los movimientos en un archivo de texto.

## Arquitectura

Arquitectura hexagonal (puertos y adaptadores):

```
app/
├── domain/          # modelos, excepciones y puertos (interfaces)
├── application/     # casos de uso (user_service)
└── infrastructure/  # adaptadores: repositorio SQL, broker RabbitMQ y router de la API
```

## Tecnologías

FastAPI · SQLAlchemy · MySQL · RabbitMQ · Docker

## Cómo correrlo

```bash
docker compose up -d
pip install -r requirements.txt
uvicorn app.main:app --reload   # API en http://localhost:8000/docs
python receive.py               # consumidor, en otra terminal
```

En `movimientos_bancarios.txt` hay un ejemplo de la salida del consumidor.

> Las credenciales del `docker-compose.yml` son solo para desarrollo local.
