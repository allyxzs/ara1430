<p align="center"><img src="assets/demo.gif" alt="ARA 1430 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1430 logo" width="120"></p>

# ARA 1430 — Mars Habitat Designer

**Una cúpula, una tripulación y agua y oxígeno ISRU — dimensionados solo en tu máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1430/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1430 dimensiona una cúpula de hábitat presurizada en Marte: superficie y volumen de aire desde el radio, necesidades netas de agua/oxígeno/comida para tripulación × días, cuánto cubre la producción ISRU, la masa almacenada que aún hay que aterrizar, un presupuesto aproximado de energía y el factor de dosis de radiación tras el blindaje de regolito.

- Corte de la cúpula con arcos de blindaje, invernadero y módulos ISRU
- Controles de tripulación, estancia, radio, blindaje, tasas ISRU y energía solar
- Filas de balance de masa y veredicto en lenguaje simple (listo / parcial / brecha)
- Gráfico de necesidades vs producción ISRU, generado por el código
- Interfaz trilingüe EN (predeterminado) / PT / ES con preferencia guardada
- CLI + local JSON API, deterministic offline demo

## Interfaz

![ARA 1430](assets/print.png)

## Gráfico generado por el propio código

![chart](assets/grafico.svg)

## Cómo ejecutarlo

Sin dependencias externas. Solo biblioteca estándar. (Python 3, standard library only)

```bash
./bin/ara1430 demo
./bin/ara1430 design exemplo/habitat.json
./bin/ara1430 grafico assets/grafico.svg
./bin/ara1430 serve   # http://127.0.0.1:14300
make check
```

## Demo determinista

```text
ARA 1430 — Mars Habitat Designer (demo, 2026-12-18)
crew 6 · 500 days · dome r=10 m · shield 2 m
- Water: need / ISRU           12.0 t / 11.0 t
- Oxygen: need / ISRU          2.5 t / 2.5 t
- Food (all stored)            5.4 t
- Solar available / needed     80 kW / 41 kW
floor 314 m2 · volume 2094 m3 · 52.4 m2/person · ISRU coverage 92% · stored 6.4 t · power 41 kW · dose factor 26%
verdict: ready
```

## Entrada de ejemplo

Consulta [`exemplo/`](exemplo/) — datos ficticios y fijos (fecha de referencia 2026-12-18), totalmente sin conexión.

## API local

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1430","porta":14300}` |
| GET | `/api/demo` | resultado de la demo determinista |
| POST | `/api/design` | cálculo principal desde JSON |

## Pruebas

```bash
make check
```

Matemática del dimensionamiento, rangos de validación, determinismo de la demo y del gráfico, diccionarios trilingües con claves idénticas y los tres README enlazándose.

## Privacidad

Local y privado: el servidor escucha solo en `127.0.0.1:14300`, sin red externa, sin CDN, sin telemetría, sin cuenta. Tus datos nunca salen de esta máquina.

## Límites honestos

Dimensionamiento aproximado con tasas por persona declaradas (agua neta 4,0, oxígeno 0,84, comida 1,8 kg/persona/día; factor de dosis exp(-blindaje/1,5 m)). No es diseño de ingeniería, certificación de soporte vital ni evaluación de seguridad radiológica. Los hábitats reales exigen ingeniería aeroespacial profesional y estándares oficiales de misión.

## Licencia

MIT — Copyright (c) 2026 allyxzs. Consulta [LICENSE](LICENSE).
