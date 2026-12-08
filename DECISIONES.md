# Decisiones

## Aceptadas

| Decisión | Motivo |
|---|---|
| Estándar = documentación aplicable a cualquier proyecto; máxima estandarización posible, con flexibilidad (no se exige que los módulos sean idénticos) | Aclaración de Juanse (2026-12-07) |
| **Objetivo principal:** albergar la documentación estándar (teoría, dashboard, aplicación) para construir procesos de punta a punta en cualquier proyecto | Decisión de Juanse (2026-12-07); es el criterio para juzgar cualquier cambio |
| Este repositorio solo centraliza información; no se mezcla con otros repos | La aplicación en proyectos se planea fuera de acá |
| Módulos iniciales: **evals**, **rag**, **llmops** | Primeras disciplinas a centralizar |
| Nombre de cara a empresas: **módulo** | Unidad aplicable por separado |
| Teoría y dashboard separados, en espejo (mismos ids) | El dashboard se aplica; la teoría es la guía para leerlo |
| Estado del indicador: hecho / no hecho ahora; valor medido después | Primero buenas prácticas; los números llegan con corridas reales |
| `agentes-sdk/` y `.claude/{agents,skills,commands,rules,workflows}` vacías | Por ahora el trabajo es solo estructurar información |
| Repo como catálogo: `README.md` + `MODULO.md` + `CATALOGO.md` por módulo | Que cualquiera que lo lea encuentre estructura, indicadores y teoría sin abrir JSON |
| Objetivo del catálogo: el proyecto solo adapta; construye una oficina de IA con orquestación de agentes, desde el repo del aplicador | Deja claro para qué existe la información y dónde termina este repo |
| Los dos HTML (teoría y dashboard) forman parte del catálogo, con su ejemplo de CRM | Decisión de Juanse: sirven de referencia completa; no se instalan en el destino |
| Marca de autoría INVISIBLE "Juan Secode 2027" en los HTML, aplicada con `scripts/marcar_autoria.py` (caracteres de ancho cero + meta author + comentario) | Decisión de Juanse: autoría sin marca visible. Determinístico, idempotente; verificable con `--verificar`. Todo HTML nuevo en `fuente/` se marca con el mismo script |
| Cada módulo tiene solo sus tres fases; fuera `orquestacion/`, `ejemplos/`, `checklist/`, `retro/` | Estaban vacías y metían ruido al catálogo; la orquestación se planea desde el aplicador |
| RAG: cada fila del dashboard se marca **práctica** o **indicador** y la teoría usa los mismos códigos (teoría v1.5, dashboard v2.2) | Decisión de Juanse; el dashboard mezclaba cosas que se hacen con resultados que se miden |
| Evals: teoría v2.4 y dashboard v1.6 reemplazan a v1.8 y v1.4. La documentación se lee en tres partes: 1 teoría, 2 pipeline, 3 dashboard y tablas | Decisión de Juanse (2026-12-08); las versiones anteriores quedan en el historial de git |
| `scripts/generar_catalogo.py` genera `CATALOGO.md` desde `indicadores.json` | Determinístico (no llama a Claude); evita que el catálogo se desincronice de la teoría |

## Aplazadas

| Candidato | Origen | Condición de activación |
|---|---|---|
| Parte de **aplicación** (`3-aplicacion/`) de todos los módulos | Prioridad actual: teoría y dashboard (Juanse, 2026-12-07) | Cuando Juanse lo pida |
| Comprobación automática del espejo teoría ↔ dashboard (mismos ids) | Verificación de cada módulo | Cuando haya dos módulos con contenido o la revisión manual falle una vez |

## Rechazadas

| Candidato | Motivo |
|---|---|
| Catálogo único teoría + dashboard | Mezclarlos ensucia lo que se aplica en los proyectos |
