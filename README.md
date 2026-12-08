# Planeación punta a punta y Dashboards

## Objetivo principal

**Albergar la documentación estándar para construir procesos de punta a punta**,
de modo que sirva a **cualquier proyecto** al que se le quiera implementar uno
de esos procesos.

Cada proceso es un **módulo** (Evals, RAG, LLMOps…) y su documentación estándar
tiene tres partes:

| Parte | Qué responde | Carpeta |
|---|---|---|
| **Teoría** | Qué es el proceso, por qué y cómo se lee su dashboard | `1-teoria/` |
| **Dashboard** | Qué hay que hacer y qué hay que medir, de punta a punta | `2-dashboard/` |
| **Aplicación** | Con qué estructura se instala en el proyecto | `3-aplicacion/` |

El proyecto **no diseña el proceso desde cero: lo adapta**.

### Qué significa "estándar"

Que la documentación **sirve para construir el proceso dentro de cualquier
proyecto**. No significa que todos los módulos tengan que ser idénticos: se
busca la **mayor estandarización posible, con flexibilidad** donde el proceso o
el proyecto lo pidan.

## Cómo se usa en un proyecto

```
1. Elegir el módulo   →  2. Adaptarlo          →  3. Construirlo
   teoría, dashboard      según el perfil          en el proyecto real,
   y aplicación           del proyecto             con aprobación humana
```

- **Adaptar:** ajustar lo flexible (qué tipos aplican, metas, rutas, prompts).
  Las partes fijas se cumplen siempre.
- **Construir:** lo hace una **oficina de inteligencia artificial** mediante una
  **orquestación de agentes**.
- **Dónde:** la adaptación y la orquestación se planean y ejecutan desde el repo
  de quien aplica. **Este repositorio solo guarda el estándar.**

## Catálogo de módulos

| Módulo | Estado | Ficha | Catálogo de indicadores |
|---|---|---|---|
| **Evals** | Con contenido: teoría v2.4 (con pipeline) y dashboard v1.6 (con tabla modelo), ambos en HTML | [MODULO.md](modulos/evals/MODULO.md) | [CATALOGO.md](modulos/evals/CATALOGO.md) — 5 tipos, 15 familias, 39 indicadores |
| **RAG** | Con contenido: teoría v1.5 y dashboard v2.2, ambos en HTML | [MODULO.md](modulos/rag/MODULO.md) | Pendiente |
| LLMOps | Andamio vacío | [modulos/llmops/](modulos/llmops/) | — |

## Cómo está pensado cada módulo

Tres fases, cada una en su carpeta:

1. **Teoría** (`1-teoria/`): la guía para leer el dashboard.
2. **Dashboard** (`2-dashboard/`): lo que se aplica en el proyecto. Primero
   buenas prácticas (hecho / no hecho); más adelante, indicadores con su valor
   medido contra la meta.
3. **Aplicación** (`3-aplicacion/`): el andamio vacío que se instala en el
   destino. Aplazada por ahora: la prioridad es teoría y dashboard.

La teoría y el dashboard son **espejo pero documentos separados**. La forma de
referencia (la que usa Evals) es: mismos tres
niveles (**Tipo > Familia > Indicador**), mismos ids, misma numeración
(`tipo.familia.indicador`, por ejemplo `1.1.1`). El dashboard declara "Basado
en: teoría vX".

### Qué viaja a un proyecto y qué no

| Parte del indicador | ¿Viaja? |
|---|---|
| **Núcleo**: nombre, qué es, técnico, simple, cuándo, por qué, metas, qué hacer con el resultado, cómo mejorar, qué mirar, dónde se guarda | Sí |
| **Aplicado**: dónde aplica, importancia sobre 10, prompt en 6 partes, variables a priorizar | Solo la estructura, vacía |
| **Ejemplos** puntuales (en los HTML de `fuente/`) | No |

## Reglas

- **Regla de oro:** el núcleo de un módulo no nombra a ningún proyecto, empresa ni cliente.
- **Regla de ejemplos:** son ilustración y no viajan.
- **Regla de entrega:** a un aplicador solo llega lo congelado en `entregas/<modulo>-vN/`; `modulos/` es trabajo en curso.
- **Datos de clientes nunca entran acá.**
- Los archivos HTML de `fuente/` son los documentos originales completos de cada módulo y forman parte del catálogo: incluyen un ejemplo de CRM de ventas a modo ilustrativo. Son referencia y no se instalan en el destino.

## Mapa del repositorio

```
_contrato-modulo/   Forma de todo módulo y contrato de aplicación (hipótesis)
modulos/<m>/        Un módulo por disciplina (trabajo en curso)
entregas/           Paquetes congelados por versión (evals-v1, …)
scripts/            Código determinístico (generar_catalogo.py, marcar_autoria.py)
DECISIONES.md       Qué se aceptó, aplazó y rechazó, con su motivo
NOTAS.md            Estado actual
```

## Documentos HTML del catálogo (Evals)

- Teoría: [criterios-evaluacion-evals-v2.4_2026-12-08.html](modulos/evals/1-teoria/fuente/criterios-evaluacion-evals-v2.4_2026-12-08.html)
- Dashboard: [dashboard-indicadores-evals-v1.6_2026-12-08.html](modulos/evals/2-dashboard/fuente/dashboard-indicadores-evals-v1.6_2026-12-08.html)

GitHub muestra el código y no la página: para verlos, descarga el archivo y
ábrelo en el navegador.

## Mantener el catálogo

`CATALOGO.md` se genera desde `1-teoria/indicadores.json`; no se edita a mano:

```
python scripts/generar_catalogo.py evals
```
