# Tasks: Consulta de Pedidos

**Input**: Design documents from `C:\Users\JOTAPE\.vscode\ProjetoFastAPI\specs\001-orders-query\`
**Prerequisites**: `plan.md`, `spec.md`, `research.md`, `data-model.md`, `contracts/orders-api.yaml`

**Tests**: Testes automatizados com `pytest` foram assumidos no plano e devem cobrir paginação, filtros, RBAC e consulta individual.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (`[US1]`, `[US2]`)
- Every task includes an exact file path

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Preparar dependências e base de testes para a feature

- [X] T001 Update development dependencies for pytest support in requirements.txt
- [X] T002 Create test package bootstrap files in tests/__init__.py, tests/contract/__init__.py, and tests/integration/__init__.py
- [X] T003 [P] Create shared API test helpers for authenticated requests in tests/conftest.py

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Ajustes estruturais necessários antes das histórias de usuário

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T004 Add persistent order creation timestamp support in app/models/models.py
- [X] T005 [P] Define reusable order query and response schemas in app/schemas/schemas.py
- [X] T006 [P] Add order query helper functions for RBAC scope and filters in app/services/order_query_service.py
- [X] T007 Align the orders contract with the final response and validation shapes in specs/001-orders-query/contracts/orders-api.yaml

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Consultar lista de pedidos (Priority: P1) 🎯 MVP

**Goal**: Entregar `GET /orders` com paginação, filtros por status e período e escopo de acesso respeitando RBAC

**Independent Test**: Chamar `GET /orders` como administrador e como usuário comum, com e sem filtros, confirmando paginação correta, resultados filtrados e bloqueio de dados fora do escopo autorizado.

### Tests for User Story 1

- [X] T008 [P] [US1] Add contract tests for paginated order listing in tests/contract/test_orders_list_contract.py
- [X] T009 [P] [US1] Add integration tests for pagination, status filter, date filter, and invalid filters in tests/integration/test_orders_list.py

### Implementation for User Story 1

- [X] T010 [US1] Replace the placeholder `GET /orders` route with paginated listing logic in app/api/order_routes.py
- [X] T011 [US1] Implement request validation and pagination metadata assembly for order listing in app/services/order_query_service.py
- [X] T012 [US1] Ensure list responses serialize only authorized orders and empty-result pages in app/schemas/schemas.py and app/api/order_routes.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Consultar pedido específico (Priority: P2)

**Goal**: Entregar `GET /orders/{id}` com detalhe do pedido, resposta para inexistente e mesma regra de autorização da listagem

**Independent Test**: Chamar `GET /orders/{id}` com pedido próprio, pedido inexistente e pedido de outro usuário, confirmando sucesso, `404` e bloqueio por permissão conforme o caso.

### Tests for User Story 2

- [X] T013 [P] [US2] Add contract tests for order detail lookup in tests/contract/test_order_detail_contract.py
- [X] T014 [P] [US2] Add integration tests for authorized, unauthorized, and missing order detail access in tests/integration/test_order_detail.py

### Implementation for User Story 2

- [X] T015 [US2] Add order detail retrieval method with RBAC enforcement in app/services/order_query_service.py
- [X] T016 [US2] Implement `GET /orders/{id}` detail endpoint in app/api/order_routes.py
- [X] T017 [US2] Extend order detail response schemas to include order items in app/schemas/schemas.py

**Checkpoint**: At this point, User Stories 1 and 2 should both work independently

---

## Phase 5: Polish & Cross-Cutting Concerns

**Purpose**: Finalizar consistência, documentação e validação cruzada

- [X] T018 [P] Document the new orders query behavior and examples in specs/001-orders-query/quickstart.md
- [X] T019 Run the full orders query test suite and capture any contract mismatches in tests/contract/test_orders_list_contract.py and tests/integration/test_order_detail.py
- [X] T020 [P] Clean up deprecated order listing behavior and remove conflicting legacy paths in app/api/order_routes.py

---

## Dependencies & Execution Order

### Phase Dependencies

- **Phase 1: Setup**: No dependencies; starts immediately.
- **Phase 2: Foundational**: Depends on Phase 1 and blocks all user stories.
- **Phase 3: US1**: Depends on Phase 2; defines the MVP.
- **Phase 4: US2**: Depends on Phase 2; can proceed after foundation and should remain independently testable.
- **Phase 5: Polish**: Depends on the user stories selected for delivery.

### User Story Dependencies

- **US1 (P1)**: Starts after Foundational; no dependency on US2.
- **US2 (P2)**: Starts after Foundational; may reuse shared query service introduced earlier but must remain independently testable.

### Within Each User Story

- Test tasks must be written before implementation tasks in the same story.
- Route implementation depends on shared schemas and query helpers from Phase 2.
- Response serialization and error handling complete each story after route wiring.

### Parallel Opportunities

- `T003`, `T005`, `T006`, and `T007` can run in parallel after the initial dependency update.
- `T008` and `T009` can run in parallel for US1.
- `T013` and `T014` can run in parallel for US2.
- `T018` and `T020` can run in parallel during polish.

---

## Parallel Example: User Story 1

```bash
Task: "Add contract tests for paginated order listing in tests/contract/test_orders_list_contract.py"
Task: "Add integration tests for pagination, status filter, date filter, and invalid filters in tests/integration/test_orders_list.py"
```

---

## Parallel Example: User Story 2

```bash
Task: "Add contract tests for order detail lookup in tests/contract/test_order_detail_contract.py"
Task: "Add integration tests for authorized, unauthorized, and missing order detail access in tests/integration/test_order_detail.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup.
2. Complete Phase 2: Foundational.
3. Complete Phase 3: User Story 1.
4. Validate `GET /orders` end to end before moving on.

### Incremental Delivery

1. Finish shared setup and foundation.
2. Deliver US1 as the first usable increment for listagem paginada.
3. Deliver US2 as the second increment for consulta individual.
4. Finish polish and cross-cutting cleanup.

### Parallel Team Strategy

1. One developer handles model/schema foundation while another prepares tests after Phase 1.
2. After Phase 2, one developer can finalize US1 route behavior while another prepares US2 tests.
3. Polish tasks can be split between documentation and route cleanup.

---

## Notes

- Every task follows the required checklist format with ID and file path.
- `[P]` marks tasks that can be executed without conflicting file dependencies.
- US1 is the suggested MVP because it delivers the highest-priority operational value first.
