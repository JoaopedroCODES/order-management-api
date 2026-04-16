# Data Model: Consulta de Pedidos

## Pedido

**Purpose**: Representa o pedido consultável tanto na listagem quanto na visualização individual.

**Fields**:

- `id`: identificador único do pedido.
- `usuario_id`: identificador do usuário dono do pedido.
- `status`: estado atual do pedido.
- `valor`: valor total calculado do pedido.
- `data_criacao`: data e hora de referência para filtros por período e ordenação.

**Validation Rules**:

- `id` deve ser um inteiro positivo.
- `usuario_id` deve referenciar um usuário existente.
- `status` deve pertencer ao conjunto de estados aceitos pelo domínio.
- `valor` não pode ser negativo.
- `data_criacao` deve existir para todos os pedidos retornados pela consulta.

**Relationships**:

- Um `Pedido` pertence a um `Usuario`.
- Um `Pedido` pode possuir múltiplos `ItemPedido`.

## CritérioConsultaPedidos

**Purpose**: Representa os parâmetros de entrada usados para restringir e paginar a listagem de pedidos.

**Fields**:

- `pagina`: número da página solicitada.
- `tamanho_pagina`: quantidade de registros por página.
- `status`: filtro opcional por estado do pedido.
- `data_inicial`: limite inferior opcional do período.
- `data_final`: limite superior opcional do período.

**Validation Rules**:

- `pagina` deve ser maior ou igual a 1.
- `tamanho_pagina` deve ser maior ou igual a 1.
- `status`, quando informado, deve ser um valor aceito.
- `data_inicial` não pode ser posterior a `data_final`.

## ResultadoPaginadoPedidos

**Purpose**: Estrutura de saída da listagem de pedidos.

**Fields**:

- `itens`: coleção de pedidos retornados na página atual.
- `pagina`: página retornada.
- `tamanho_pagina`: quantidade configurada para a página.
- `total_itens`: total de pedidos visíveis para o filtro aplicado.
- `total_paginas`: número total de páginas disponíveis.

**Validation Rules**:

- `total_itens` deve ser maior ou igual a zero.
- `total_paginas` deve ser maior ou igual a zero.
- `itens` deve refletir apenas pedidos visíveis ao usuário autenticado.

## Regras de Autorização

- Usuário administrador pode consultar qualquer pedido.
- Usuário não administrador só pode consultar pedidos em que `usuario_id` corresponda ao seu próprio identificador.
- A mesma regra de autorização vale para a listagem e para a consulta individual.

## Transições de Estado Relevantes

Esta feature não cria novos estados de pedido. Ela apenas observa os estados existentes para filtrar e exibir pedidos.
