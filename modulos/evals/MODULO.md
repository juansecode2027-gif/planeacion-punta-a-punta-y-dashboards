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
| Teoría y pipeline | v2.4 (2026-12-08) — [HTML completo](1-teoria/fuente/criterios-evaluacion-evals-v2.4_2026-12-08.html) y [`indicadores.json`](1-teoria/indicadores.json) (núcleo generalizado, tomado de la v1.8) |
| Dashboard y tabla | v1.6 (2026-12-08) — [HTML completo](2-dashboard/fuente/dashboard-indicadores-evals-v1.6_2026-12-08.html) (aún sin generalizar) |
| Catálogo | [CATALOGO.md](CATALOGO.md) — 39 indicadores, generado desde la teoría |
| Indicador principal | ★ `exactitud` (% de aciertos contra la respuesta esperada) |
| Madurez y variantes | [MADUREZ.md](MADUREZ.md) (propuesta sin aprobar) |

## Cómo se lee la documentación

| Parte | Qué es | Dónde está |
|---|---|---|
| **1. Teoría** | Los 5 tipos, 15 familias y 39 indicadores, con las 3 formas de calificar y las 4 reglas para casos | Teoría v2.4, pestaña "Criterios de evaluación" |
| **2. Pipeline** | Las 10 fases de punta a punta y qué indicadores se llenan solos (21), en parte (15) o no (3) | Teoría v2.4, pestaña "Pipeline de punta a punta" |
| **3. Dashboard y tablas** | El checklist de los 39 indicadores (hecho / no hecho) y la tabla modelo de calificación | Dashboard v1.6: el checklist y, aparte, la "Tabla modelo de calificación" |

Hoy el pipeline vive como pestaña dentro del HTML de teoría y la tabla modelo
como tema dentro del HTML del dashboard.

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
| `1-teoria/` | HTML v2.4 en `fuente/` (parte del catálogo, con ejemplo de CRM); núcleo en JSON, aún sin las secciones nuevas |
| `2-dashboard/` | HTML v1.6 en `fuente/` (parte del catálogo); contrato de datos y vista pendientes |
| `3-aplicacion/plantillas/` | Pendiente |
