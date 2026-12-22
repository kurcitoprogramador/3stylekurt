<div align="center">

# 3stylekurt

**¿GP? ¿Y ese cuál era?** App de escritorio para repasar mis algoritmos de 3-style, un método para armar el cubo Rubik a ciegas: te tira un par de letras y tú respondes con los dedos.

[**El script**](sesi%C3%B3n%20de%20estudio%20kurt%20%283style%29.py) &nbsp;·&nbsp; [El Excel con los algoritmos](algoritmos.xlsx) &nbsp;·&nbsp; [Cómo correrla](#si-quieres-correrla-en-tu-compu)

</div>

## De qué va esto

Armar el cubo a ciegas con 3-style suena lindo hasta que te toca aprenderte cientos de algoritmos. Cada par de letras tiene el suyo. Si no los repasas, se te van.

Esta app es para repasarlos. Te muestra un par de letras, haces el algoritmo de memoria y recién después miras la respuesta. Soy Kurt y la hice para mis sesiones de estudio.

Es una ventana de escritorio hecha con Python y Tkinter. Los algoritmos no están en el código: viven en un Excel, `algoritmos.xlsx`, y la app los lee con pandas.

| Algoritmos de aristas | Algoritmos de esquinas | Algoritmos de paridad | Palabras para memorizar |
|:---:|:---:|:---:|:---:|
| 438 | 378 | 21 | 378 |

Por si recién llegas a esto:

- **3-style:** resuelves las piezas de dos en dos. Cada par de letras es un algoritmo que mueve tres piezas: el *buffer* y las dos que nombran las letras.
- ***Buffer*:** la pieza desde la que arrancas siempre. Aquí es UF para aristas y UFR para esquinas, y así se llaman las hojas del Excel.
- ***Commutator* (conmutador):** un algoritmo con la forma A, B, deshacer A, deshacer B. Se escribe `[U2 , R' D R]`. Si lleva un *setup* delante se escribe `[U : [R D' R' , U2]]`: haces U, el conmutador, y deshaces U.

## Lo que puedes hacer

### Practicar por sets

Un *set* son todos los pares que empiezan con la misma letra. Eliges aristas o esquinas, marcas uno o varios sets y arrancas.

- La app te muestra el par y su palabra asociada. En inglés eso es un *letter pair*: la palabra con la que memorizas las dos letras.
- Con **Enter** ves el algoritmo.
- Con la **flecha derecha** pasas al siguiente par.
- ¿Te salió mal? Dale **Enter** otra vez con el algoritmo a la vista. Ese par vuelve a la cola y te va a salir de nuevo.

Los pares salen al azar y no se repiten, salvo los que mandaste de vuelta. Hay un contador que te dice por cuál vas. También hay un cronómetro: lo arrancas tú con un botón y, cuando sale el último par, se detiene y te muestra tu tiempo.

### Sacar los algoritmos de un memo

Está en la pestaña "Ingresar Pares". Escribes las letras de tu memo todas seguidas, le das a "Mostrar Algoritmos" y la app las corta de dos en dos. Con `gpnp` en esquinas busca GP y NP. Te lista el algoritmo de cada par: primero aristas, después esquinas.

Esos dos pares, tal como los saca la app de la hoja `UFR`:

| Par | Algoritmo |
|:---:|---|
| GP | `[U R U' : [R' D' R , U2]]` |
| NP | `[R' U : [R U R' , D']]` |

Si en esquinas escribes un número impar de letras, la app toma la última como paridad. *Parity* es justo eso: te sobra una letra y toca cerrar con un algoritmo aparte. Lo busca en la hoja de paridad y te lo pone al final de la lista.

## Lo que trae el Excel

La app lee las tablas así: la columna es la primera letra del par y la fila es la segunda.

| Hoja | Qué tiene | ¿La usa la app? |
|---|---|:---:|
| `UF` | Aristas. Tabla de 22 letras por 22, con 438 algoritmos | Sí |
| `UFR` | Esquinas. Tabla de 21 letras por 21, con 378 algoritmos | Sí |
| `UFR Parity Algs` | Un algoritmo de paridad por letra, 21 en total | Sí |
| `Letter Pairs` | Una palabra por par, 378 en total | Sí |
| `2Twists`, `3Twists` | Esquinas giradas en su sitio | No |
| `2Flips` | Aristas volteadas en su sitio | No |
| `UF-UR 2C`, `times UF` | Más casos y unos tiempos anotados | No |

Las hojas que la app no usa están para abrirlas en Excel y consultarlas ahí.

No todo son conmutadores. En aristas hay 48 casillas escritas sin corchetes, casi todas secuencias normales o apodos como "Uperm lateral".

## Qué archivo es qué

- **`sesión de estudio kurt (3style).py`**: la app completa. Es la que tienes que correr.
- **`algoritmos.xlsx`**: los datos.
- **`3style` y `3stylealgs`**: dos borradores más simples de la misma idea, guardados sin la extensión `.py`. `3style` te deja elegir aristas o esquinas, saca dos letras al azar y te enseña su algoritmo, nada más. `3stylealgs` ya separa por sets y muestra la palabra, pero nunca llama a su `main()`: tal cual, no abre nada.

## Si quieres correrla en tu compu

Necesitas Python 3 con Tkinter, más pandas y openpyxl, que es lo que pandas usa para leer el Excel.

```bash
git clone https://github.com/kurcitoprogramador/3stylekurt.git
cd 3stylekurt
pip install pandas openpyxl
```

Antes de abrirla hay un paso a mano. La ruta al Excel está escrita en el código y es una ruta de Windows que sólo existe en la compu donde la armé. Abre `sesión de estudio kurt (3style).py`, busca la línea `archivo = ...` dentro de `main()` y pon la ruta de tu copia de `algoritmos.xlsx`. Si te lo saltas, sólo verás un aviso de que no se encontró el archivo.

Después:

```bash
python "sesión de estudio kurt (3style).py"
```

## Lo que le falta

Es un proyecto viejo y personal. Te cuento lo que sé que cojea:

- No tiene pruebas automáticas (*tests*) ni instalador.
- La ruta del Excel va fija en el código, como te conté arriba.
- En aristas faltan 2 de los 440 algoritmos: G-L y D-B.
- La paridad sólo está para esquinas. Si te sobra una letra en aristas, la app te dice que no la soporta.
- 8 de las 21 letras de paridad no las encuentra (F, C, J, K, P, N, H y S). En el Excel están guardadas con un espacio al final.
- Las palabras están en inglés y casi ninguna empieza con alguna de las dos letras del par: sólo 34 de 378. Algunas son groseras.
- La hoja de palabras usa las 21 letras de esquinas y la app la reusa para aristas. Por eso 68 de los 438 pares de aristas salen como "Sin palabra asociada": los 40 que llevan la letra Y y otros 28 cuya casilla está vacía en esa hoja.
