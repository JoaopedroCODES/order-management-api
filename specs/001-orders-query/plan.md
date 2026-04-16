# Implementation Plan: Consulta de Pedidos

**Branch**: `001-orders-query` | **Date**: 2026-04-15 | **Spec**: [spec.md](C:\Users\JOTAPE\.vscode\ProjetoFastAPI\specs\001-orders-query\spec.md)
**Input**: Feature specification from `C:\Users\JOTAPE\.vscode\ProjetoFastAPI\specs\001-orders-query\spec.md`

## Summary

Adicionar consultas de pedidos por meio de uma listagem paginada com filtros por status e período, além de uma consulta individual por identificador, reutilizando a autenticação JWT existente e as regras atuais de RBAC baseadas em administrador versus dono do pedido.

## Technical Context

**Language/Version**: Python 3.x (versão exata não declarada no repositório)  
**Primary Dependencies**: FastAPI, SQLAlchemy, Pydantic, JOSE JWT, Uvicorn  
**Storage**: SQLite (`banco.db`) via SQLAlchemy ORM  
**Testing**: Pytest para testes de API e regras de autorização, a ser introduzido junto da feature  
**Target Platform**: Serviço web backend executado em ambiente servidor  
**Project Type**: API web monolítica  
**Performance Goals**: Respostas de consulta devem permanecer rápidas para paginação e filtros básicos de pedidos  
**Constraints**: Respeitar autenticação JWT existente, reaproveitar RBAC atual, manter compatibilidade com a estrutura atual de rotas e schemas, introduzir suporte confiável a filtro por data  
**Scale/Scope**: Escopo limitado ao domínio de pedidos, com dois novos fluxos de leitura e ajustes no modelo/contratos correspondentes

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

O arquivo `C:\Users\JOTAPE\.vscode\ProjetoFastAPI\.specify\memory\constitution.md` contém apenas placeholders e não define princípios operacionais verificáveis. Sem gates normativos ativos, o plano segue os padrões observados no repositório:

- Manter autenticação e autorização existentes como fonte de verdade.
- Limitar a mudança ao domínio de pedidos e seus contratos.
- Registrar explicitamente qualquer lacuna estrutural descoberta durante o desenho.

**Gate Status (pre-research)**: PASS

## Project Structure

### Documentation (this feature)

```text
specs/001-orders-query/
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
│   └── orders-api.yaml
└── tasks.md
```

### Source Code (repository root)

```text
app/
├── api/
│   ├── auth_routes.py
│   └── order_routes.py
├── dependencies/
│   └── dependencies.py
├── models/
│   └── models.py
├── schemas/
│   └── schemas.py
├── services/
├── config.py
├── main.py
└── security.py
```

**Structure Decision**: O projeto é uma API backend única organizada em `app/`, com rotas HTTP em `app/api`, dependências de autenticação em `app/dependencies`, modelos ORM em `app/models` e contratos de entrada/saída em `app/schemas`. A implementação desta feature deve permanecer dentro dessa estrutura.

## Phase 0 Research

- Confirmar como representar paginação e filtros sem quebrar o padrão atual das rotas de pedidos.
- Resolver a lacuna entre a spec, que exige filtro por período, e o modelo atual `Pedido`, que ainda não expõe um campo de data.
- Definir o contrato de autorização para listagem versus consulta individual usando a regra já implementada de `usuario.admin` e `usuario.id == pedido.usuario_id`.
- Adotar um padrão de testes automatizados para cobrir paginação, filtros e RBAC nas novas rotas.

## Phase 1 Design

- Adicionar ou expor no modelo de pedido uma data de criação que permita filtragem por período.
- Definir schemas de resposta para listagem paginada e detalhe de pedido.
- Substituir a rota placeholder `GET /orders/` por listagem real e adicionar `GET /orders/{id}`.
- Preservar a coerência com a autorização já adotada nas operações de cancelamento e adição de itens.

## Post-Design Constitution Check

Após o desenho proposto, continuam sem existir gates normativos ativos no arquivo de constituição. O plano permanece aderente às restrições práticas do código atual e não introduz violações conhecidas.

**Gate Status (post-design)**: PASS

## Complexity Tracking

Nenhuma exceção de complexidade identificada neste planejamento.
