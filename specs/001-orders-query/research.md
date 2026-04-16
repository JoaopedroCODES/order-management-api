# Research: Consulta de Pedidos

## Decision 1: Reutilizar o escopo de acesso já existente

**Decision**: A listagem deve mostrar todos os pedidos para administradores e apenas os pedidos do próprio usuário para não administradores. A consulta individual deve usar a mesma regra.

**Rationale**: O código atual já aplica esse padrão nas rotas de cancelamento e manipulação de itens, usando `usuario.admin` e comparação com `pedido.usuario_id`. Reaproveitar a regra reduz risco de inconsistência comportamental.

**Alternatives considered**:

- Criar um novo sistema de permissões por ação: rejeitado porque extrapola o escopo da feature e duplicaria a lógica de RBAC já disponível.
- Permitir que qualquer usuário autenticado liste todos os pedidos: rejeitado por violar a expectativa expressa na spec sobre respeitar permissões existentes.

## Decision 2: Introduzir uma data de referência persistida no pedido

**Decision**: O domínio de `Pedido` deve ter um campo de data persistido para servir de base ao filtro por período.

**Rationale**: A spec exige filtro por data, mas o modelo atual contém apenas `id`, `status`, `usuario_id` e `valor`. Sem uma data persistida, qualquer filtro por período seria artificial ou impossível de validar corretamente.

**Alternatives considered**:

- Filtrar por data derivada de outra entidade: rejeitado porque o modelo atual não expõe relacionamento temporal confiável.
- Adiar o filtro por período para uma versão futura: rejeitado porque a capacidade faz parte do escopo obrigatório da feature.

## Decision 3: Padronizar a listagem em `GET /orders`

**Decision**: A rota base de pedidos deve deixar de retornar uma mensagem placeholder e passar a fornecer a listagem paginada com filtros opcionais.

**Rationale**: A spec pede explicitamente uma consulta de lista em `GET /orders`. O roteador atual já usa o prefixo `/orders`, então a alteração é localizada e consistente com a estrutura da API.

**Alternatives considered**:

- Manter a listagem em `/orders/listar`: rejeitado porque criaria dois pontos de acesso concorrentes para a mesma função.
- Criar uma nova sub-rota como `/orders/search`: rejeitado porque a listagem com filtros já cobre o caso de busca solicitado.

## Decision 4: Expor metadados de paginação junto com os pedidos

**Decision**: A resposta de listagem deve incluir itens da página atual e metadados suficientes para o cliente entender total, página atual e tamanho da página.

**Rationale**: A spec exige paginação navegável e resultados consistentes. Sem metadados, o consumidor não consegue determinar se há novas páginas ou validar o contexto da resposta.

**Alternatives considered**:

- Retornar apenas a lista de pedidos: rejeitado por não satisfazer o requisito funcional de navegação paginada.
- Usar cabeçalhos HTTP como única fonte de paginação: rejeitado porque o projeto atual já retorna dados em corpo JSON simples e não há padrão estabelecido de cabeçalhos paginados.

## Decision 5: Validar filtros inválidos antes de consultar dados

**Decision**: Status inválido, intervalo de datas inconsistente e parâmetros de paginação fora do intervalo permitido devem gerar resposta de erro clara antes da busca no banco.

**Rationale**: Isso atende FR-009 e evita resultados silenciosamente incorretos, especialmente em consultas com múltiplos parâmetros.

**Alternatives considered**:

- Ignorar filtros inválidos e retornar resultados parciais: rejeitado por gerar comportamento ambíguo.
- Corrigir parâmetros automaticamente: rejeitado porque escondia erro de uso e dificultaria testes objetivos da API.

## Decision 6: Introduzir pytest como base de testes automatizados da feature

**Decision**: A cobertura automatizada desta feature deve ser escrita com pytest, focando nas rotas de leitura, filtros, paginação e regras de autorização.

**Rationale**: O repositório não declara hoje um framework de testes, mas a stack FastAPI/SQLAlchemy se integra de forma natural com pytest. Isso resolve a lacuna do plano sem abrir outra fase de clarificação.

**Alternatives considered**:

- Implementar a feature sem testes automatizados: rejeitado por aumentar o risco de regressão em regras de acesso.
- Adotar `unittest` padrão: rejeitado por oferecer menos aderência ao ecossistema comum de testes de APIs Python neste contexto.
