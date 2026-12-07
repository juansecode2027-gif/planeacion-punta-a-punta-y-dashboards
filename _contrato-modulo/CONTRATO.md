# Contrato de módulo — HIPÓTESIS

> Estado: hipótesis. Se fija al terminar y revisar el módulo Evals.
> Es la forma de referencia: se sigue lo máximo posible, y un módulo puede
> apartarse cuando su proceso lo pida, mientras sirva para construirlo en
> cualquier proyecto.

## 1. Forma de todo módulo

```
modulos/<m>/
├── MODULO.md                   Ficha: nombre, versión de teoría, versión de dashboard
├── 1-teoria/                   Guía: niveles con los campos del núcleo + guías generales
├── 2-dashboard/
│   ├── contrato-datos/         Formato de los resultados que alimentan el valor medido
│   └── vista/                  Vista del dashboard (stack por defecto)
├── 3-aplicacion/
│   ├── plantillas/             Andamio vacío que se instala en el destino
│   └── aplicado.plantilla.md   Estructura vacía de "En tu proyecto" por indicador
├── CATALOGO.md                 Generado desde la teoría
└── perfil.plantilla.md         Perfil del proyecto destino (decide qué se adapta)
```

### Tres niveles en espejo

Nivel 1 (Tipo) > Nivel 2 (Familia) > Nivel 3 (Indicador, id fijo). El nombre de
los niveles puede cambiar por módulo; la forma de tres niveles no. Numeración
`t.f.i`. Un indicador puede marcarse ★ principal.

### Campos del indicador

| Grupo | Viaja | Qué contiene |
|---|---|---|
| Núcleo | Sí | Nombre, intro, técnico, simple, cuándo, por qué, metas, qué haría un AI engineer, cómo mejorar, qué mirar, dónde se guarda |
| Aplicado | Vacío | Dónde aplica, importancia /10, prompt en 6 partes, variables a priorizar — lo llena el aplicador |
| Ejemplo | No | Casos puntuales, solo en los documentos de `fuente/` |

No se crean carpetas por adelantado. El checklist, cuando exista, es un archivo
`CHECKLIST.md` en el módulo. La orquestación se planea desde el repo de quien
aplica, no acá.

## 2. Contrato de aplicación (para cualquier aplicador)

1. **Dos modos de entrada:** desde cero, o mejorar/reestructurar lo existente.
2. **Flexibilidad dirigida:** partes fijas (siempre), partes adaptables (según el
   perfil), variables no contempladas (decide el aplicador y lo anota en
   `ADAPTACIONES.md` del destino).
3. **Todo el contenido vive en el proyecto destino.**
4. **El aplicador guarda solo:** números (estado y valores), acceso al repo y su
   propio aprendizaje. Sin datos del cliente.
5. **Intervención directa sobre el proyecto, con aprobación humana.** Nada entra a
   la versión principal sin aprobación.
6. **Ciclo de calidad:** construye o mejora → el humano revisa con `CHECKLIST.md`
   → corrige → repite hasta pasar. Lo que generaliza vuelve al módulo.
7. **No se borra nada sin aprobación.** En modo mejorar, antes de mover algo se
   lista quién lo referencia.
