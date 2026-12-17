# Jerarquía de memoria — diagramas de bloques (nivel 1 y 2)

Documentación de la jerarquía de memoria del procesador superescalar del curso: **mapeo directo**, diseño modular y señales tipadas.
Contiene la especificación de tamaños, los diagramas de bloques de **nivel 1** (procesador) y **nivel 2** (un núcleo) y la tabla de señales tipadas.

> **Estado:** la estructura (L1 y L2 separadas en instrucciones y datos, L3 compartida, bus a memoria principal) la definió el grupo.
> **La cantidad de núcleos y todos los tamaños son una propuesta**, no una especificación del profesor: están alineados con los apuntes del curso anterior (líneas de 64 B, direcciones de 32 bits, L1 de 32 KiB) y con la configuración base de gem5 de ese curso. Lo que falta decidir está en [Decisiones abiertas](#decisiones-abiertas).
> No hay código en el repositorio: solo diagramas y especificación.

## Índice

1. [Arquitectura](#1-arquitectura)
2. [Tamaños de las memorias](#2-tamaños-de-las-memorias)
3. [Diagrama de bloques de nivel 1: el procesador](#3-diagrama-de-bloques-de-nivel-1-el-procesador)
4. [Diagrama de bloques de nivel 2: un núcleo](#4-diagrama-de-bloques-de-nivel-2-un-núcleo)
5. [Señales tipadas](#5-señales-tipadas)
6. [Ejemplo: una dirección recorriendo la jerarquía](#6-ejemplo-una-dirección-recorriendo-la-jerarquía)
7. [Decisiones abiertas](#decisiones-abiertas)
8. [Cómo editar los diagramas](#cómo-editar-los-diagramas)

---

## 1. Arquitectura

- **Varios núcleos** en el procesador (propuesta: 4). Cada núcleo tiene sus propias **L1 y L2, separadas en instrucciones y datos**: L1I, L1D, L2I y L2D.
- Una **L3 compartida y unificada** en el centro del procesador, a la que llegan todos los núcleos a través de una interconexión (por definir).
- Desde la L3, una **interfaz de bus** conecta con la **memoria principal**, que es un bloque **externo** al procesador. El protocolo del bus se define más adelante.
- Todas las cachés son de **mapeo directo** (1 vía): la opción más sencilla.

## 2. Tamaños de las memorias

Parámetros comunes: **dirección de 32 bits**, **línea de 64 B** (offset de 6 bits) en todos los niveles, **mapeo directo**.

| Memoria | Cantidad | Capacidad | Tipo | Líneas | Offset | Índice | Tag | Bits por entrada de tags | Matriz de tags |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|
| **L1I** | 1 por núcleo | 32 KiB | instrucciones, solo lectura | 512 | 6 | 9 | 17 | 18 (tag 17 + V) | 1,125 KiB |
| **L1D** | 1 por núcleo | 32 KiB | datos | 512 | 6 | 9 | 17 | 19 (tag 17 + V + D) | 1,188 KiB |
| **L2I** | 1 por núcleo | 256 KiB | instrucciones, solo lectura | 4096 | 6 | 12 | 14 | 15 (tag 14 + V) | 7,5 KiB |
| **L2D** | 1 por núcleo | 256 KiB | datos | 4096 | 6 | 12 | 14 | 16 (tag 14 + V + D) | 8,0 KiB |
| **L3** | 1 compartida | 8 MiB | unificada | 131072 | 6 | 17 | 9 | 11 (tag 9 + V + D) | 176 KiB |
| **Memoria principal** | 1 (externa) | 4 GiB direccionables | principal | — | — | — | — | — | — |

- **V** = bit de validez, **D** = bit de suciedad (*dirty*). Las cachés de instrucciones no tienen D porque nunca se escriben.
- Con 4 núcleos, el almacenamiento privado de cachés es 4 × (32 + 32 + 256 + 256) KiB = 2304 KiB, más la L3 de 8192 KiB.

**Fórmulas** (todas las cifras de la tabla salen de aquí):

```
líneas  = capacidad / 64
offset  = log2(64)        = 6
índice  = log2(líneas)
tag     = 32 − índice − offset
matriz de tags = líneas × (tag + 1 [+ 1 si escribible])
```

Ejemplo, L3: 8 MiB / 64 = 131 072 líneas → índice = 17 → tag = 32 − 17 − 6 = 9 → entrada de 9 + 1 + 1 = 11 bits → 131 072 × 11 = 1 441 792 bits = 176 KiB.

## 3. Diagrama de bloques de nivel 1: el procesador

![Nivel 1: procesador](diagramas/01_nivel1_procesador.png)

Fuente editable: [`diagramas/01_nivel1_procesador.svg`](diagramas/01_nivel1_procesador.svg) (generado por [`herramientas/diagramas/bloques.py`](../../herramientas/diagramas/bloques.py)).

La L3 queda en el centro y los núcleos la rodean: los núcleos 0 y 1 a la izquierda y los 2 y 3 a la derecha, **espejados**, de modo que el datapath de cada núcleo siempre avanza hacia la L3. La memoria principal está arriba, fuera de la frontera del chip.

**Bloques**

| Bloque | Qué hace |
|---|---|
| Núcleo *i* (×4) | Contiene **Instruction Logic**, **Load/Store Logic** y la **ALU** (*Arithmetic and Logic Unit*), más sus L1I, L1D, L2I y L2D. Instruction Logic se une al lado de instrucciones; Load/Store Logic, al de datos. La ALU no se comunica con la jerarquía de memoria. |
| Interconexión núcleos ↔ L3 | **Por definir** (crossbar, anillo o bus). Arbitra los 8 puertos (4 núcleos × instrucciones/datos) y etiqueta cada petición con su origen (`port_id_t`). |
| L3 compartida | Caché de mapeo directo, unificada, write-back. |
| Interfaz de bus | **Por definir.** Traduce `line_req_t` / `line_rsp_t` al protocolo del bus. |
| Memoria principal | Bloque externo al procesador. |

**Enlaces**

| Enlace | Entre | Petición | Respuesta |
|---|---|---|---|
| `l2i_dn` | L2I de cada núcleo → interconexión | `line_req_t` | `line_rsp_t` |
| `l2d_dn` | L2D de cada núcleo → interconexión | `line_req_t` | `line_rsp_t` |
| `l3` | interconexión → L3 | `l3_req_t` | `l3_rsp_t` |
| `mem` | L3 → interfaz de bus | `line_req_t` | `line_rsp_t` |
| bus de memoria | interfaz de bus ↔ memoria principal | por definir | por definir |

## 4. Diagrama de bloques de nivel 2: un núcleo

![Nivel 2: jerarquía de memoria de un núcleo](diagramas/02_nivel2_nucleo.png)

Fuente editable: [`diagramas/02_nivel2_nucleo.svg`](diagramas/02_nivel2_nucleo.svg).

Define las cuatro cachés privadas de un núcleo y sus señales. **Todo el hardware que no es jerarquía de memoria queda abstraído** en la caja negra del núcleo.

| Enlace | Entre | Petición | Respuesta |
|---|---|---|---|
| `imem` | núcleo (Instruction Logic) → L1I | `cpu_req_t` | `cpu_rsp_t` |
| `dmem` | núcleo (Load/Store Logic) → L1D | `cpu_req_t` | `cpu_rsp_t` |
| `l1i_dn` | L1I → L2I | `line_req_t` | `line_rsp_t` |
| `l1d_dn` | L1D → L2D | `line_req_t` | `line_rsp_t` |
| `l2i_dn` | L2I → interconexión / L3 | `line_req_t` | `line_rsp_t` |
| `l2d_dn` | L2D → interconexión / L3 | `line_req_t` | `line_rsp_t` |

**L1 recibe palabras** (`cpu_req_t`, 32 bits) y de L1 hacia abajo **todo viaja en líneas de 64 B** (`line_req_t`). Por eso cada L1 hace internamente la conversión palabra ↔ línea (selección de palabra y máscara de bytes). Las rutas de instrucciones y de datos están separadas de punta a punta, hasta la interconexión.

Política propuesta: L1D, L2D y L3 son **write-back + write-allocate**; las cachés de instrucciones son de solo lectura. Cada caché atiende una petición a la vez (bloqueante).

## 5. Señales tipadas

Regla: **todo puerto y todo cable usa uno de estos tipos**; no se usan anchos sueltos.

### 5.1 Tipos básicos

| Tipo | Ancho | Significado |
|---|---:|---|
| `addr_t` | 32 | Dirección de byte. |
| `word_t` | 32 | Palabra del núcleo (`DATA_W`, ajustable a la ISA que se elija). |
| `strb_t` | 4 | Habilitación por byte de una palabra. |
| `line_t` | 512 | Línea de caché (64 B). |
| `lmask_t` | 64 | Habilitación por byte de una línea. |
| `port_id_t` | 3 | Origen de una petición en la L3: núcleo (2 bits) + lado instrucciones/datos (1 bit). |
| `mem_op_e` | 1 | `OP_RD = 0`, `OP_WR = 1`. |

### 5.2 Estructuras de los enlaces

| Tipo | Campos (de MSB a LSB) | Ancho |
|---|---|---:|
| `cpu_req_t` | `op: mem_op_e` · `addr: addr_t` (alineada a palabra) · `wdata: word_t` · `wstrb: strb_t` | 69 |
| `cpu_rsp_t` | `rdata: word_t` · `err: logic` | 33 |
| `line_req_t` | `op: mem_op_e` · `addr: addr_t` (alineada a línea) · `wdata: line_t` · `wmask: lmask_t` | 609 |
| `line_rsp_t` | `rdata: line_t` · `err: logic` | 513 |
| `l3_req_t` | `port_id: port_id_t` · `req: line_req_t` | 612 |
| `l3_rsp_t` | `port_id: port_id_t` · `rsp: line_rsp_t` | 516 |

`wdata`, `wmask` y `wstrb` se ignoran cuando `op = OP_RD`. Un *writeback* completo usa `wmask` con todos los bits en 1. `err = 1` indica un acceso inválido.

### 5.3 Tipos que dependen de la memoria (internos de cada caché)

| Memoria | `index_t` | `tag_t` | `tag_entry_t` |
|---|---:|---:|---:|
| L1I | 9 | 17 | 18 (`valid`, `tag_t`) |
| L1D | 9 | 17 | 19 (`valid`, `dirty`, `tag_t`) |
| L2I | 12 | 14 | 15 |
| L2D | 12 | 14 | 16 |
| L3 | 17 | 9 | 11 |

### 5.4 Handshake

Cada sentido de cada enlace tiene su par `valid/ready`, con nombre `<enlace>_req_valid`, `<enlace>_req_ready`, `<enlace>_rsp_valid`, `<enlace>_rsp_ready`. Una transferencia ocurre en el flanco de `clk` en que `valid ∧ ready`. Todos los módulos reciben `clk` y `rst_n` (reset activo en bajo).

## 6. Ejemplo: una dirección recorriendo la jerarquía

Dirección `0x1234ABCD` (línea base `0x1234ABC0`, offset 13):

| Memoria | Tag | Índice |
|---|---:|---:|
| L1I / L1D | `0x2469` | 175 |
| L2I / L2D | `0x048D` | 687 |
| L3 | `0x024` | 53935 |

Cada nivel recalcula tag e índice con **su** geometría a partir de la misma `addr`; por eso una línea puede estar en L1 y no en L3, y dos direcciones que chocan en L1 no tienen por qué chocar en L3.

## Decisiones abiertas

Cosas que asumí y hay que confirmar con el profesor o decidir en el grupo:

| # | Tema | Propuesta actual |
|---|---|---|
| 1 | **Coherencia de datos entre núcleos** | Sin definir. L1D y L2D son privadas sobre una L3 compartida: si dos núcleos escriben el mismo dato hace falta un protocolo. Cambia las señales de la L3. |
| 2 | Cantidad de núcleos | 4. |
| 3 | Tamaños y latencias | Los de la tabla; latencias sin definir. |
| 4 | Interconexión núcleos ↔ L3 | Por definir (crossbar, anillo o bus); se propone etiquetar el origen con `port_id_t`. |
| 5 | Protocolo del bus de memoria | Por definir; hoy se supone `line_req_t` / `line_rsp_t` hasta la interfaz de bus. |
| 6 | Inclusión entre niveles | Sin imponerla. |
| 7 | Política de escritura | Write-back + write-allocate. |
| 8 | Ancho de palabra / ISA | 32 bits (`DATA_W`). |
| 9 | Puertos de memoria del núcleo | Uno de instrucciones y uno de datos. Un superescalar real pedirá varias cargas y almacenamientos por ciclo. |
| 10 | Cachés bloqueantes o no bloqueantes | Bloqueantes; un superescalar querrá MSHR. |

## Cómo editar los diagramas

Los diagramas se generan con [`herramientas/diagramas/bloques.py`](../../herramientas/diagramas/bloques.py) (Python, sin dependencias). Cada coordenada es explícita, así que las líneas son siempre rectas y a 90°. El SVG es la fuente; el PNG sale de él.

```bash
python herramientas/diagramas/bloques.py          # regenera los .svg
python herramientas/diagramas/bloques.py --png    # además exporta los .png (requiere Edge o Chrome)
```

Convenciones: datapath de izquierda a derecha, flechas con `señal: tipo_t`, azul = instrucciones, verde = datos, violeta = compartido, naranja = memoria principal, caja punteada = hardware abstraído o por definir.

Al cambiar un tamaño o el tipo de una señal, actualiza **el script, los PNG y las tablas de este documento** en el mismo commit.

Material de apoyo del curso anterior: [`S04_Presentacion_Cache.md`](../context/md/S04_Presentacion_Cache.md), [`S05_Enunciados_cache_con_solucion.md`](../context/md/S05_Enunciados_cache_con_solucion.md), [`S03_Presentacion_Memoria_Capitulo_8.md`](../context/md/S03_Presentacion_Memoria_Capitulo_8.md), [`S08_Presentacion_Capitulo7_ILP.md`](../context/md/S08_Presentacion_Capitulo7_ILP.md).
