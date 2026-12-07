# Notas

## Estado (se reescribe, no se acumula)

- **2026-12-06** — Repositorio solo de información. Andamio de carpetas creado
  para `evals`, `rag` y `llmops`. **Evals** ya tiene sus dos artefactos:
  - Teoría v1.8: `modulos/evals/1-teoria/fuente/criterios-evaluacion-evals-v1.8.html`
    (original, con ejemplos) y `modulos/evals/1-teoria/indicadores.json`
    (generalizado: núcleo + andamio de rutas).
  - Dashboard v1.4: `modulos/evals/2-dashboard/fuente/dashboard-indicadores-evals-v1.4.html`
    (original, sin generalizar).
  - Los HTML de `fuente/` son parte del catálogo (con ejemplo de CRM, por
    decisión de Juanse) y no se instalan en el destino. 
- Repo como catálogo: `README.md` (raíz), `modulos/evals/MODULO.md` y
  `modulos/evals/CATALOGO.md` (generado con `scripts/generar_catalogo.py`).
- **RAG** (2026-12-07): teoría v1.4 y dashboard v2.1 en `modulos/rag/*/fuente/`;
  falta `indicadores.json` y catálogo. `llmops` sigue vacío.
- **Siguiente:** dashboard de Evals (hecho / no hecho, contrato de datos,
  "Basado en: teoría v1.8") y vista; plantillas de `3-aplicacion/`; checklist;
  revisión de Juanse; congelar `entregas/evals-v1`.
