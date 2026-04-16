# Quickstart: Consulta de Pedidos

## Objetivo

Implementar a leitura de pedidos com:

- `GET /orders` para listagem paginada.
- Filtros opcionais por status e período.
- `GET /orders/{id}` para detalhe.
- Respeito ao escopo atual de autorização.

## Passos de Implementação

1. Atualize o modelo `Pedido` para incluir a data usada no filtro por período.
2. Crie schemas de resposta para item de pedido, detalhe de pedido e resultado paginado.
3. Ajuste `app/api/order_routes.py` para transformar a rota base em listagem real.
4. Adicione a rota de consulta individual por identificador.
5. Aplique o filtro de autorização:
   - administrador vê todos os pedidos;
   - usuário comum vê apenas os próprios pedidos.
6. Valide paginação, status e intervalo de datas antes da consulta.
7. Garanta respostas claras para:
   - pedido inexistente;
   - pedido sem permissão;
   - filtros inválidos;
   - listagem vazia.
8. Execute `python -m pytest tests/contract tests/integration` para validar contratos e cenários de autorização.

## Verificações Sugeridas

1. Consultar `GET /orders` como administrador sem filtros.
2. Consultar `GET /orders` como usuário comum e confirmar escopo limitado.
3. Consultar `GET /orders` com filtro por status.
4. Consultar `GET /orders` com intervalo de datas válido.
5. Consultar `GET /orders` com intervalo inválido e confirmar erro.
6. Consultar `GET /orders/{id}` com pedido próprio.
7. Consultar `GET /orders/{id}` com pedido de outro usuário e confirmar bloqueio.
8. Consultar `GET /orders/{id}` com identificador inexistente.
