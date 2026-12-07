# Módulo Evals

Disciplina: evaluar con datos, y no por intuición, si un modelo, un prompt o un
agente está listo. Una eval es una prueba repetible: casos de ejemplo, lo que
responde la IA, lo esperado y un número o veredicto.

## Objetivo

Que cualquier proyecto que requiera Evals **solo tenga que adaptar** esta
estructura y no diseñarla desde cero. La construcción la lleva a cabo una
**oficina de inteligencia artificial** mediante una **orquestación de
agentes**, planeada desde el repo de quien aplica (no desde este). Este módulo
le entrega el catálogo, la teoría y el andamio vacío.

| | |
|---|---|
| Teoría | v1.8 — [HTML completo](1-teoria/fuente/criterios-evaluacion-evals-v1.8.html) y [`indicadores.json`](1-teoria/indicadores.json) (núcleo generalizado) |
| Dashboard | v1.4 — [HTML completo](2-dashboard/fuente/dashboard-indicadores-evals-v1.4.html) (aún sin generalizar) |
| Catálogo | [CATALOGO.md](CATALOGO.md) — 39 indicadores, generado desde la teoría |
| Indicador principal | ★ `exactitud` (% de aciertos contra la respuesta esperada) |

## Estructura de la teoría: 5 tipos, 15 familias, 39 indicadores

| Tipo | Familias | Indicadores |
|---|---|---|
| 1. Evals de respuesta | Calidad · Forma · Confiabilidad · Seguridad · Eficiencia · Cómo se califica | 21 |
| 2. Evals para agentes | Uso de herramientas · Trayectoria · Conversaciones de varios turnos | 6 |
| 3. Evals de RAG | Recuperación · Uso del contexto recuperado | 4 |
| 4. Evals del calificador | Comparación A vs B · Acuerdo con humanos | 4 |
| 5. Evals en el tiempo | Regresión · Offline vs producción | 4 |

Detalle indicador por indicador en el [catálogo](CATALOGO.md).

## Cómo se enlazan teoría y dashboard

Mismos ids y numeración. La teoría explica cada indicador (qué es, meta, cómo
mejorarlo, qué mirar, dónde se guarda); el dashboard es lo que se aplica en el
proyecto: estado hecho / no hecho y, después, el valor medido contra la meta.
El dashboard declara "Basado en: teoría v1.8". Si cambia la teoría, se revisa
el dashboard.

## Andamio que se instala en el proyecto destino

Solo se crean las carpetas de los tipos que aplican al proyecto.

```
proyecto/
├── CLAUDE.md · DECISIONES.md · NOTAS.md      (se les suma lo de Evals)
├── .github/workflows/evals.yml               (si usa CI)
└── evals/
    ├── PROXIMOS-PASOS.md
    ├── prompts/                              (o donde el proyecto ya los tenga)
    ├── casos/
    │   ├── 1-respuesta/<id>.jsonl
    │   ├── 2-agentes/<id>.jsonl
    │   ├── 3-rag/<id>.jsonl
    │   ├── 4-calificador/<id>.jsonl
    │   └── 5-tiempo/<id>.jsonl
    ├── rubricas/                             un .md por criterio
    ├── reglas/                               pruebas automáticas en código
    ├── umbrales.json                         mínimos que bloquean el lanzamiento
    └── resultados/
        ├── linea-base.json
        ├── monitoreo/
        └── AAAA-MM-DD_prompt-vN/
```

La plantilla vacía vive en `3-aplicacion/plantillas/` (pendiente de llenar).

## Estado de las carpetas del módulo

| Carpeta | Estado |
|---|---|
| `1-teoria/` | HTML v1.8 en `fuente/` (parte del catálogo, con ejemplo de CRM); núcleo en JSON |
| `2-dashboard/` | HTML v1.4 en `fuente/` (parte del catálogo); contrato de datos y vista pendientes |
| `3-aplicacion/plantillas/` | Pendiente |
| `orquestacion/`, `checklist/`, `ejemplos/`, `retro/` | Vacías a propósito, por llenar |
