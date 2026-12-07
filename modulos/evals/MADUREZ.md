# Evals por nivel de madurez y variantes — PROPUESTA

> Propuesta del 2026-12-07, sin aprobar. No reemplaza los 5 tipos de la teoría:
> es una vista adicional sobre los mismos 39 ids, para que un proyecto elija su
> nivel, sume sus variantes y sepa qué le toca construir. Cada indicador está en
> un solo lugar.

## Por nivel de madurez

| Nivel | Qué es | Indicadores |
|---|---|---|
| **Básico** | Casos con respuesta esperada, reglas en código y revisión a mano | `exactitud` ★, `formato`, `instrucciones`, `reglas`, `humana` (5) |
| **Avanzado** | Listo para producción: rúbrica, juez calibrado y nada se publica si empeora | `cobertura`, `fidelidad`, `relevancia`, `tono`, `longitud`, `consistencia`, `robustez`, `limite`, `costo`, `latencia`, `tokens`, `juez`, `acuerdo_jh`, `estab_juez`, `regresion`, `puerta` (16) |
| **Continuo** | Se mide en vivo y se comparan versiones | `brecha`, `deriva`, `pairwise`, `sesgo_pos` (4) |

## Variantes especializadas

| Variante | Cuándo se agrega | Indicadores |
|---|---|---|
| **Agentes** | Usa herramientas o ejecuta acciones | `herr_correcta`, `args`, `pasos_razonables`, `pasos_extra`, `tarea_completa` (5) |
| **RAG** | Responde desde documentos propios | `recall_docs`, `precision_docs`, `uso_ctx`, `abstencion` (4) |
| **Conversacional** | Hay varios turnos | `contexto_turnos` (1) |
| **Seguridad** | Habla con clientes o ve datos personales | `rechazos`, `sensibles`, `manipulacion`, `sesgo` (4) |

## Abierto

- Conversacional tiene un solo indicador: o se le agregan, o se une con Agentes.
- No hay nada para SQL ni multimodal.
- Seguridad es obligatoria desde el nivel avanzado en cualquier sistema que atienda clientes.
