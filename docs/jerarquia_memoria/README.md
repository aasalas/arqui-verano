# Jerarquía de memoria L1 / L2 / L3 — diagramas de bloques

Documentación de la jerarquía de memoria del procesador superescalar del curso: **mapeo directo**, diseño modular y señales tipadas.
Contiene la especificación de tamaños, los diagramas de bloques de **nivel 1** (sistema) y **nivel 2** (interior de cada bloque) y la tabla de señales tipadas.

> **Estado:** los tamaños y las políticas son una **propuesta nuestra**, no una especificación del profesor. Están alineados con lo que muestran los apuntes del curso anterior (L1 separada en instrucciones y datos, L2 y L3 unificadas, líneas de 64 B, direcciones de 32 bits) y con la configuración base de gem5 del proyecto 2 (32 kB / 32 kB / 256 kB). Lo que falta confirmar está en [Decisiones abiertas](#decisiones-abiertas).
> No hay código en el repositorio: solo diagramas y especificación.

## Índice

1. [Tamaños de las memorias](#1-tamaños-de-las-memorias)
2. [Diagrama de bloques de nivel 1: la jerarquía](#2-diagrama-de-bloques-de-nivel-1-la-jerarquía)
3. [Diagramas de bloques de nivel 2](#3-diagramas-de-bloques-de-nivel-2)
4. [Señales tipadas](#4-señales-tipadas)
5. [Ejemplo: una dirección recorriendo la jerarquía](#5-ejemplo-una-dirección-recorriendo-la-jerarquía)
6. [Decisiones abiertas](#decisiones-abiertas)
7. [Cómo editar los diagramas](#cómo-editar-los-diagramas)

---

## 1. Tamaños de las memorias

Parámetros comunes: **dirección de 32 bits**, **línea de 64 B** (offset de 6 bits) en todos los niveles, **mapeo directo** (1 vía).

| Nivel | Capacidad | Tipo | Líneas | Offset | Índice | Tag | Bits por entrada de tags | Matriz de tags |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| **L1I** | 32 KiB | instrucciones, solo lectura | 512 | 6 | 9 | 17 | 18 (tag 17 + V) | 1,12 KiB |
| **L1D** | 32 KiB | datos | 512 | 6 | 9 | 17 | 19 (tag 17 + V + D) | 1,19 KiB |
| **L2** | 256 KiB | unificada | 4096 | 6 | 12 | 14 | 16 (tag 14 + V + D) | 8,00 KiB |
| **L3** | 2 MiB | unificada | 32768 | 6 | 15 | 11 | 13 (tag 11 + V + D) | 52,00 KiB |
| **RAM** | 16 MiB modelada | principal | 262144 | — | — | — | — | — |

- **V** = bit de validez, **D** = bit de suciedad (*dirty*). L1I no tiene D porque nunca se escribe.
- La RAM modelada es de 16 MiB (parámetro `MEM_BYTES`); el **espacio direccionable** sigue siendo 2^32 B = 4 GiB. Un acceso fuera de la RAM modelada responde `err = 1`.

**Fórmulas** (todas las cifras de la tabla salen de aquí):

```
líneas  = capacidad / 64
offset  = log2(64)        = 6
índice  = log2(líneas)
tag     = 32 − índice − offset
matriz de tags = líneas × (tag + 1 [+ 1 si escribible])
```

Ejemplo, L2: 256 KiB / 64 = 4096 líneas → índice = 12 → tag = 32 − 12 − 6 = 14 → entrada de 14 + 1 + 1 = 16 bits → 4096 × 16 = 65 536 bits = 8 KiB.

## 2. Diagrama de bloques de nivel 1: la jerarquía

![Nivel 1: jerarquía de memoria](diagramas/01_nivel1_jerarquia.png)

Fuente: [`diagramas/01_nivel1_jerarquia.mmd`](diagramas/01_nivel1_jerarquia.mmd).

**Bloques**

| Bloque | Módulo | Qué hace |
|---|---|---|
| Fetch / LSU | (CPU, por diseñar) | Piden instrucciones y datos **por palabra** (`cpu_req_t`). |
| Adaptador | `cpu_word_adapter` (×2) | Convierte un acceso por palabra en una petición por línea y devuelve la palabra pedida. |
| L1I, L1D, L2, L3 | `cache_dm` (×4) | **El mismo módulo** instanciado cuatro veces; solo cambian `CACHE_BYTES` y `WRITABLE`. |
| Árbitro | `arb2` | Une los dos puertos de L1 en el único puerto superior de L2. |
| RAM | `main_mem` | Memoria principal modelada. |

**Enlaces** (cada uno lleva `req` hacia abajo y `rsp` hacia arriba, con handshake `valid/ready` en cada sentido):

| Enlace | De → a | Petición | Respuesta |
|---|---|---|---|
| `imem` | Fetch → adaptador I | `cpu_req_t` | `cpu_rsp_t` |
| `dmem` | LSU → adaptador D | `cpu_req_t` | `cpu_rsp_t` |
| `l1i_up` | adaptador I → L1I | `line_req_t` | `line_rsp_t` |
| `l1d_up` | adaptador D → L1D | `line_req_t` | `line_rsp_t` |
| `l1i_dn` | L1I → `arb2` | `line_req_t` | `line_rsp_t` |
| `l1d_dn` | L1D → `arb2` | `line_req_t` | `line_rsp_t` |
| `l2_up` | `arb2` → L2 | `line_req_t` | `line_rsp_t` |
| `l3_up` | L2 → L3 | `line_req_t` | `line_rsp_t` |
| `mem` | L3 → RAM | `line_req_t` | `line_rsp_t` |

## 3. Diagramas de bloques de nivel 2

Cada diagrama es el interior de un bloque del nivel 1.

### 3.1 Interior de `cache_dm` (L1I, L1D, L2 y L3)

![Nivel 2: interior de cache_dm](diagramas/02_nivel2_cache_dm.png)

Fuente: [`diagramas/02_nivel2_cache_dm.mmd`](diagramas/02_nivel2_cache_dm.mmd).

| Bloque | Función |
|---|---|
| `addr_split` | Separa la dirección en `tag_t` e `index_t`. El offset es 0 porque la petición ya viene alineada a línea. |
| `tag_array` | `2^INDEX_W` entradas `tag_entry_t = {valid, dirty, tag}`. |
| `data_array` | `2^INDEX_W` líneas `line_t`. |
| `hit_cmp` | `hit = valid ∧ (tag_leído == tag_pedido)`; `victim_dirty = valid ∧ dirty`. |
| `line_merge` | Mezcla `wdata` con `wmask` sobre la línea actual (escritura que acierta, o escritura tras traer la línea). |
| `dn_req_gen` | Arma la petición hacia abajo: **refill** (`OP_RD` de la línea pedida) o **writeback** (`OP_WR` de la línea víctima, con dirección `{victim_tag, index, 0}`). |
| `cache_ctrl` | Máquina de estados que secuencia todo lo anterior (ver 3.2). |

`INDEX_W` y `TAG_W` salen de `CACHE_BYTES` (tabla del apartado 1). `WRITABLE = 0` (solo L1I) elimina el bit `dirty` y el estado de writeback.

### 3.2 Máquina de estados de `cache_ctrl`

![Nivel 2: FSM del controlador](diagramas/04_nivel2_fsm_cache_ctrl.png)

Fuente: [`diagramas/04_nivel2_fsm_cache_ctrl.mmd`](diagramas/04_nivel2_fsm_cache_ctrl.mmd). `state: cache_state_e` (3 bits).

Política propuesta: **write-back + write-allocate**, una petición a la vez (caché bloqueante).

### 3.3 Interior de `cpu_word_adapter`

![Nivel 2: adaptador palabra a línea](diagramas/03_nivel2_adaptador_palabra_linea.png)

Fuente: [`diagramas/03_nivel2_adaptador_palabra_linea.mmd`](diagramas/03_nivel2_adaptador_palabra_linea.mmd).

Con este adaptador, **todas las cachés hablan en líneas**, y L1 no necesita lógica distinta a L2 o L3. La ranura (`word_sel_t`, 4 bits: 16 palabras de 4 B por línea) se guarda en `slot_q` hasta que llega la respuesta.

### 3.4 Interior de `arb2`

![Nivel 2: árbitro](diagramas/05_nivel2_arb2.png)

Fuente: [`diagramas/05_nivel2_arb2.mmd`](diagramas/05_nivel2_arb2.mmd).

Como L2 atiende una petición a la vez, basta un registro `owner_q` que recuerde quién ganó para devolverle la respuesta.

## 4. Señales tipadas

Regla: **todo puerto y todo cable usa uno de estos tipos**; no se usan anchos sueltos.

### 4.1 Tipos básicos

| Tipo | Ancho | Significado |
|---|---:|---|
| `addr_t` | 32 | Dirección de byte. |
| `word_t` | 32 | Palabra del CPU (`DATA_W`, ajustable a la ISA que elija el curso). |
| `strb_t` | 4 | Habilitación por byte de una palabra. |
| `line_t` | 512 | Línea de caché (64 B). |
| `lmask_t` | 64 | Habilitación por byte de una línea. |
| `word_sel_t` | 4 | Palabra dentro de una línea (16 palabras). |
| `mem_op_e` | 1 | `OP_RD = 0`, `OP_WR = 1`. |
| `cache_state_e` | 3 | `C_IDLE`, `C_LOOKUP`, `C_WRITEBACK`, `C_REFILL`, `C_RESP`. |

### 4.2 Estructuras de los enlaces

| Tipo | Campos (orden de MSB a LSB) | Ancho |
|---|---|---:|
| `cpu_req_t` | `op: mem_op_e` · `addr: addr_t` (alineada a palabra) · `wdata: word_t` · `wstrb: strb_t` | 69 |
| `cpu_rsp_t` | `rdata: word_t` · `err: logic` | 33 |
| `line_req_t` | `op: mem_op_e` · `addr: addr_t` (alineada a línea) · `wdata: line_t` · `wmask: lmask_t` | 609 |
| `line_rsp_t` | `rdata: line_t` · `err: logic` | 513 |

`wdata`/`wmask`/`wstrb` se ignoran cuando `op = OP_RD`. Un *writeback* completo usa `wmask` con todos los bits en 1.

### 4.3 Tipos que dependen del nivel (internos de `cache_dm`)

| Nivel | `index_t` | `tag_t` | `tag_entry_t` |
|---|---:|---:|---:|
| L1I | 9 | 17 | 18 (`valid`, `tag_t`) |
| L1D | 9 | 17 | 19 (`valid`, `dirty`, `tag_t`) |
| L2 | 12 | 14 | 16 |
| L3 | 15 | 11 | 13 |

### 4.4 Handshake

Cada sentido de cada enlace tiene su par `valid/ready`, con nombre `<enlace>_req_valid`, `<enlace>_req_ready`, `<enlace>_rsp_valid`, `<enlace>_rsp_ready`. Una transferencia ocurre en el flanco de `clk` en que `valid ∧ ready`. Todos los módulos reciben `clk` y `rst_n` (reset activo en bajo).

Interfaz de `cache_dm` (parámetros `CACHE_BYTES`, `WRITABLE`):

| Puerto | Dir. | Tipo |
|---|---|---|
| `clk`, `rst_n` | in | `logic` |
| `up_req_valid` / `up_req_ready` | in / out | `logic` |
| `up_req` | in | `line_req_t` |
| `up_rsp_valid` / `up_rsp_ready` | out / in | `logic` |
| `up_rsp` | out | `line_rsp_t` |
| `dn_req_valid` / `dn_req_ready` | out / in | `logic` |
| `dn_req` | out | `line_req_t` |
| `dn_rsp_valid` / `dn_rsp_ready` | in / out | `logic` |
| `dn_rsp` | in | `line_rsp_t` |

## 5. Ejemplo: una dirección recorriendo la jerarquía

Dirección `0x1234ABCD` (línea base `0x1234ABC0`, offset 13):

| Nivel | Tag | Índice |
|---|---:|---:|
| L1I / L1D | `0x2469` | 175 |
| L2 | `0x048D` | 687 |
| L3 | `0x0091` | 21167 |

Cada nivel recalcula tag e índice con **su** geometría a partir de la misma `addr` de `line_req_t`; por eso una línea puede estar en L1 y no en L2, y dos direcciones que chocan en L1 no tienen por qué chocar en L3.

## Decisiones abiertas

Cosas que asumí y hay que confirmar con el profesor o decidir en el grupo:

| # | Tema | Propuesta actual |
|---|---|---|
| 1 | Tamaños y latencias de cada nivel | Los de la tabla; latencias sin definir. |
| 2 | L1 separada (Harvard) o unificada | Separada: L1I + L1D. |
| 3 | Inclusión entre niveles | Sin imponerla (no inclusiva ni exclusiva). |
| 4 | Política de escritura | Write-back + write-allocate. |
| 5 | Ancho de palabra / ISA | 32 bits (`DATA_W`). |
| 6 | Puertos de memoria del CPU | Uno de instrucciones y uno de datos. Un superescalar real pedirá varias cargas/almacenamientos por ciclo. |
| 7 | Cachés bloqueantes o no bloqueantes | Bloqueantes (una petición a la vez); un superescalar querrá MSHR. |
| 8 | Prefetch, coherencia | Fuera de alcance (un solo núcleo). |

## Cómo editar los diagramas

Los `.mmd` son la fuente; los `.png` se generan de ellos. GitHub también dibuja los `.mmd` directamente al abrirlos.

```bash
# desde la raíz del repo; requiere Node.js. Usa un Chrome/Edge ya instalado:
#   pptr.json = { "executablePath": "<ruta a msedge.exe o chrome.exe>", "args": ["--no-sandbox"] }
PUPPETEER_SKIP_DOWNLOAD=1 npx -y @mermaid-js/mermaid-cli@11 -p pptr.json \
  -i docs/jerarquia_memoria/diagramas/01_nivel1_jerarquia.mmd \
  -o docs/jerarquia_memoria/diagramas/01_nivel1_jerarquia.png -s 2 -b white
```

Al cambiar un tamaño o el tipo de una señal, actualiza **el `.mmd`, el `.png` y las tablas de este documento** en el mismo commit.

Material de apoyo del curso anterior: [`S04_Presentacion_Cache.md`](../context/md/S04_Presentacion_Cache.md), [`S05_Enunciados_cache_con_solucion.md`](../context/md/S05_Enunciados_cache_con_solucion.md), [`S03_Presentacion_Memoria_Capitulo_8.md`](../context/md/S03_Presentacion_Memoria_Capitulo_8.md), [`S08_Presentacion_Capitulo7_ILP.md`](../context/md/S08_Presentacion_Capitulo7_ILP.md).
