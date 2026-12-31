---
fontes:
  - https://github.com/donnemartin/system-design-primer | ae9bbd7b02d90b98662 | CC-BY-4.0 | 2026-12-31
---

# Filas: back pressure e entrega duplicada

Fila que cresce demais pode ficar maior que a memória, causando cache misses, leituras em disco e lentidão. Back pressure limita o tamanho da fila para manter vazão e tempo de resposta dos jobs já enfileirados; com a fila cheia, o cliente recebe server busy ou HTTP 503 e tenta depois, talvez com exponential backoff.

Na escolha do broker: Redis pode perder mensagens; Amazon SQS pode entregá-las duas vezes.

Termos: back pressure, message queue, HTTP 503, exponential backoff, SQS, fila, sobrecarga

## Fontes

- donnemartin/system-design-primer `README.md#L1357`: "If queues start to grow significantly, the queue size can become larger than memory"
- donnemartin/system-design-primer `README.md#L1357`: "Once the queue fills up, clients get a server busy or HTTP 503 status code to try again later."
- donnemartin/system-design-primer `README.md#L1343`: "is useful as a simple message broker but messages can be lost."
- donnemartin/system-design-primer `README.md#L1347`: "has the possibility of messages being delivered twice."
