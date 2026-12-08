# Notas

## Estado (se reescribe, no se acumula)

- **2026-12-06** — Repositorio solo de información. Andamio de carpetas creado
  para `evals`, `rag` y `llmops`. **Evals** ya tiene sus dos artefactos:
  - Teoría **v2.4** (2026-12-08, con pipeline de 10 fases):
    `modulos/evals/1-teoria/fuente/criterios-evaluacion-evals-v2.4_2026-12-08.html`;
    `indicadores.json` sigue tomado de la v1.8 (los 39 indicadores no cambiaron).
  - Dashboard **v1.6** (2026-12-08, con tabla modelo de calificación):
    `modulos/evals/2-dashboard/fuente/dashboard-indicadores-evals-v1.6_2026-12-08.html`.
  - Los HTML de `fuente/` son parte del catálogo (con ejemplo de CRM, por
    decisión de Juanse) y no se instalan en el destino.
  - Pendiente en Evals: el dashboard dice "Basado en teoría v1.8" (la vigente es
    v2.4); erratas "hay quy" (2); "Este curso no la cubre" en Latencia; el
    registro de la v1.8 dice 14 familias y son 15.
- Repo como catálogo: `README.md` (raíz), `modulos/evals/MODULO.md` y
  `modulos/evals/CATALOGO.md` (generado con `scripts/generar_catalogo.py`).
- **RAG** (2026-12-07): teoría v1.5 y dashboard v2.2 en `modulos/rag/*/fuente/`,
  con cada fila marcada práctica / indicador y mismos códigos. Pendiente: 27
  filas sin sección en la teoría, 11 indicadores sin meta, `indicadores.json` y
  catálogo. `llmops` sigue vacío.
- **Siguiente (foco: teoría y dashboard; aplicación aplazada):** Evals,
  generalizar el dashboard v1.4 contra la teoría v1.8; RAG, completar las 27
  filas sin sección y las 11 metas; LLMOps, cargar sus documentos.
