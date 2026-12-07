# Planeación punta a punta y Dashboards — biblioteca de módulos

## Objetivo principal

Albergar la **documentación estándar para construir procesos de punta a punta**
(teoría, dashboard y aplicación), que sirva a **cualquier proyecto** al que se le
quiera implementar uno de esos procesos. El proyecto no lo diseña desde cero: lo
adapta. Todo cambio en este repo se juzga contra este objetivo.

**"Estándar"** = la documentación sirve para construir el proceso dentro de
cualquier proyecto. No exige que todos los módulos sean idénticos: se busca la
mayor estandarización posible, con flexibilidad. La forma de tres niveles y los
mismos ids es la referencia, no una condición para aceptar un módulo.

## Qué es

Un **producto independiente**: una biblioteca de **módulos**, uno por proceso
(de entrada Evals, RAG y LLMOps). Si alguien contrata "móntame Evals", la
estructura ya existe y solo hay que adaptarla al proyecto.

Acá **solo se estructura la información**. Cómo se aplica un módulo en un
proyecto concreto lo planea y ejecuta **el aplicador, desde su propio repo**.

## Cada módulo tiene tres fases

1. **Teoría** (`1-teoria/`): la guía para leer el dashboard.
2. **Dashboard** (`2-dashboard/`): lo que se aplica en el proyecto. Buenas
   prácticas (hecho / no hecho) y, más adelante, indicadores con su valor medido
   contra la meta.
3. **Aplicación** (`3-aplicacion/`): el andamio vacío que se instala en el
   destino. Puede tener frontend propio o no (Evals no lo tiene).

Teoría y dashboard son **espejo pero documentos separados**: mismos tres niveles
(Tipo > Familia > Indicador), mismos ids, misma numeración. El dashboard declara
"Basado en: teoría vX".

## Reglas

- **Regla de oro:** el núcleo de un módulo no nombra a ningún proyecto, empresa ni
  cliente. Ningún proyecto concreto es especial.
- **Regla de ejemplos:** los ejemplos puntuales son solo ilustración (van en los
  documentos de `fuente/`) y **no viajan** al destino.
- **Regla de entrega:** a un aplicador solo llega lo congelado en
  `entregas/<modulo>-vN/`. Lo que está en `modulos/` es trabajo en curso.
- **Este repositorio no se mezcla con otros.** Acá solo se centraliza la
  información de los módulos; cómo y dónde se aplica se planea fuera de acá.
- **Datos de clientes nunca entran acá.** Lo aprendido en una aplicación vuelve
  al módulo solo si le sirve a otro proyecto.
- Juanse entrega cada documentación ya organizada con el molde de tres niveles.
  El taller la generaliza: separa núcleo, parte aplicada (viaja vacía) y ejemplos.

## Estructura

```
_contrato-modulo/   Forma de todo módulo + contrato de aplicación (hipótesis hasta cerrar Evals)
modulos/<m>/        Un módulo por disciplina (trabajo en curso)
entregas/           Paquetes congelados por versión (evals-v1, …)
```

`agentes-sdk/` y las carpetas de `.claude/` existen vacías a propósito; `scripts/` solo tiene código determinístico
(`generar_catalogo.py` y `marcar_autoria.py`, sin Claude). Nada se automatiza sin pasar por `DECISIONES.md`.

## Memoria mínima

`NOTAS.md` tiene una sola sección de estado: se reescribe, no se acumula.
