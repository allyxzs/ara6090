# Curador de Fiestas y Tradiciones del Barrio · ARA 6090

![demo](assets/demo.gif)

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

[![CI](https://github.com/allyxzs/ara6090/actions/workflows/ci.yml/badge.svg)](https://github.com/allyxzs/ara6090/actions/workflows/ci.yml)

<img src="assets/logo.svg" width="84" align="right" alt="Curador de Fiestas y Tradiciones del Barrio logo">

**Organizador del puesto y la jornada comunitaria de la fiesta.** Crystal, local-first, trilingual (EN/PT/ES).

## Qué hace

Organizador del puesto y la jornada comunitaria de la fiesta. La demo es offline y determinista: misma entrada, misma salida, siempre.

- Inventaría antes de comprar: el puesto falla en lo básico que falta, no en la decoración.
- Manipulación de alimentos, caja y permisos siguen reglas locales; cada uno con responsable nombrado.
- El progreso es información, no presión: una semana de ciudad más lenta es un dato para el plan, y la vida real marca el ritmo antes que cualquier plazo.
- Todo queda en este dispositivo: exporta una copia JSON local bajo tu control; nada sobre tus vecinos, tu casa o ti se envía a ningún lugar.

![Captura de pantalla](assets/print.png)

## Cómo ejecutarlo

Necesitas [Crystal](https://crystal-lang.org/install/) 1.10+ (sin shards, solo stdlib).

```sh
make demo     # deterministic demo
make serve    # web UI + API
make check    # format, specs, demo, chart diff, build
```

Luego abre <http://127.0.0.1:60900> — EN por defecto, PT/ES en el selector (preferencia guardada).

## Ejemplo real (demo determinista)

Entradas (ver `exemplo/entrada.json`):

- **Elementos del puesto y la jornada por organizar** = `90.0`
- **Ya organizados** = `36.0`
- **Organizados por semana** = `9.0`
- **Semanas hasta la fiesta** = `5.0`

Salidas:

- **Falta organizar**: `54.0`
- **Necesario por semana**: `10.8`
- **Proyección de organizados**: `81.0`
- **Progreso hasta aquí (%)**: `40.0`

```console
$ ./bin/ara6090 demo
Neighborhood Festivals & Traditions Curator
{"agent": "ara6090", "name": "Neighborhood Festivals & Traditions Curator", "inputs": [90.0, 36.0, 9.0, 5.0], "result": [54.0, 10.8, 81.0, 40.0]}
$ ./bin/ara6090 calculate 90.0 36.0 9.0 5.0 1
```

![Headline figure by pace](assets/grafico.svg)

## API

| Route | Description |
|---|---|
| `GET /` | Trilingual web UI |
| `GET /api/health` | `{"ok":true,"agent":"ara6090","port":60900}` |
| `GET /api/demo` | Deterministic demo as JSON |
| `POST /api/calculate` | `{"a":..,"b":..,"c":..,"d":..,"variant":1}` → result JSON |

## Arquitectura

Programa Crystal único: núcleo de cálculo puro, CLI y `HTTP::Server` de la stdlib ligado solo a `127.0.0.1`. La página trilingüe (EN por defecto, PT, ES, preferencia guardada en `localStorage`) va integrada en el binario; la misma fórmula corre en el navegador, la CLI y `POST /api/calculate`, y las pruebas fijan los tres en los mismos números.

## Privacidad

Local y privado: sin cuenta, sin nube, sin telemetría, sin peticiones externas. Tus vecinos, tu casa y tus notas nunca salen de esta máquina; exportar e importar son archivos JSON locales bajo tu control.

## Límites honestos

Herramienta educativa y local: sin cuentas, sin rastreo, nada sale de este dispositivo y ningún dato de vecinos o de tu casa se envía a ningún lugar. No reemplaza a un profesional calificado ni a los servicios de emergencia y no da recomendación personalizada de salud o seguridad. Respeta el patrimonio, las reglas locales y los permisos; en multitudes o emergencias, sigue a las autoridades locales y llama a los servicios de emergencia. Manipulación de alimentos, caja y permisos siguen reglas locales; cada uno con responsable nombrado.

## Pruebas

`make check` ejecuta `crystal tool format --check`, `crystal spec` (matemática del núcleo con caso verificado a mano, factor de ritmo, validación, límites educativos en los tres idiomas, export/import local, página trilingüe, ejemplo de accesibilidad - enlace de salto, foco visible, aria-live, movimiento reducido, texto alternativo - READMEs enlazados, gráfico determinista), la demo, diff del gráfico y build limpio.

## Licencia

MIT © 2026 allyxzs. Part of the ARA family (60xx · Neighborhood, City & Urban Life).
