# Planeación punta a punta y Dashboards

Biblioteca de **módulos**, uno por disciplina de IA, aplicable a **cualquier
proyecto o empresa**. Si alguien necesita "montar Evals", la estructura ya
existe y solo hay que adaptarla al proyecto.

Este repositorio **solo estructura información**. Cómo se aplica un módulo en
un proyecto concreto se planea y ejecuta fuera de acá, desde el repo de quien
aplica.

## Objetivo

Que **cualquier proyecto** que necesite implementar un módulo (por ejemplo,
Evals) **solo tenga que adaptarlo**, y no diseñarlo desde cero. La estructura,
los indicadores y la teoría ya están definidos acá; el proyecto aporta su
contexto.

- **Adaptar** = ajustar lo que el módulo deja flexible según el perfil del
  proyecto (qué tipos aplican, metas, rutas, prompts). Las partes fijas se
  cumplen siempre.
- **Construir** = llevar esa estructura adaptada al proyecto real: carpetas,
  casos, rúbricas, reglas, umbrales y dashboard.
- **Quién construye:** una **oficina de inteligencia artificial**, mediante una
  **orquestación de agentes** que parte de este catálogo. La orquestación se
  planea y ejecuta **fuera de este repositorio**, desde el repo de quien
  aplica; acá solo queda la información que esa oficina necesita.

```
Catálogo (este repo)  →  Adaptación al proyecto  →  Construcción
 estructura, indicadores,   perfil del proyecto,       oficina de IA que orquesta
 teoría, andamio vacío      decisiones del aplicador   agentes, con aprobación humana
```

## Catálogo de módulos

| Módulo | Estado | Ficha | Catálogo de indicadores |
|---|---|---|---|
| **Evals** | Con contenido: teoría v1.8 y dashboard v1.4, ambos en HTML | [MODULO.md](modulos/evals/MODULO.md) | [CATALOGO.md](modulos/evals/CATALOGO.md) — 5 tipos, 15 familias, 39 indicadores |
| **RAG** | Con contenido: teoría v1.4 y dashboard v2.1, ambos en HTML | [MODULO.md](modulos/rag/MODULO.md) | Pendiente |
| LLMOps | Andamio vacío | [modulos/llmops/](modulos/llmops/) | — |

## Cómo está pensado cada módulo

Tres fases, cada una en su carpeta:

1. **Teoría** (`1-teoria/`): la guía para leer el dashboard.
2. **Dashboard** (`2-dashboard/`): lo que se aplica en el proyecto. Primero
   buenas prácticas (hecho / no hecho); más adelante, indicadores con su valor
   medido contra la meta.
3. **Aplicación** (`3-aplicacion/`): el andamio vacío que se instala en el
   destino.

La teoría y el dashboard son **espejo pero documentos separados**: mismos tres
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

- Teoría: [criterios-evaluacion-evals-v1.8.html](modulos/evals/1-teoria/fuente/criterios-evaluacion-evals-v1.8.html)
- Dashboard: [dashboard-indicadores-evals-v1.4.html](modulos/evals/2-dashboard/fuente/dashboard-indicadores-evals-v1.4.html)

GitHub muestra el código y no la página: para verlos, descarga el archivo y
ábrelo en el navegador.

## Mantener el catálogo

`CATALOGO.md` se genera desde `1-teoria/indicadores.json`; no se edita a mano:

```
python scripts/generar_catalogo.py evals
```
