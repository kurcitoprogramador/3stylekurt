import pandas as pd
import tkinter as tk
from tkinter import messagebox
import random
import os
from tkinter import ttk

print("Inicio del script.")

def cargar_algoritmos(archivo, tipo, hoja_pairs):
    try:
        print(f"Cargando archivo Excel para {tipo}...")
        df_algoritmos = pd.read_excel(archivo, sheet_name=tipo, engine='openpyxl', index_col=0)
        df_pairs = pd.read_excel(archivo, sheet_name=hoja_pairs, engine='openpyxl', index_col=0)
        
        pares_validos = {}
        for set_letra in df_algoritmos.columns:
            letras_validas = df_algoritmos.index[df_algoritmos[set_letra].notna()].tolist()
            if letras_validas:
                pares_validos[set_letra] = letras_validas
        
        print(f"Archivo Excel para {tipo} cargado exitosamente.")
        return df_algoritmos, df_pairs, pares_validos
    except Exception as e:
        messagebox.showerror("Error de archivo", f"No se pudo cargar el archivo para {tipo}: {e}")
        print(f"Error al cargar el archivo para {tipo}: {e}")
        return None, None, None

def cargar_paridad_ufr(archivo):
    try:
        print("Cargando hoja de paridad UFR...")
        df_parity = pd.read_excel(archivo, sheet_name="UFR Parity Algs", engine='openpyxl')
        if "Sticker" not in df_parity.columns:
            messagebox.showerror("Error de archivo", "La hoja UFR Parity Algs no tiene la columna 'Sticker'.")
            return None
        df_parity.set_index("Sticker", inplace=True)
        print("Hoja de paridad UFR cargada exitosamente.")
        return df_parity
    except Exception as e:
        messagebox.showerror("Error de archivo", f"No se pudo cargar la hoja UFR Parity Algs: {e}")
        print(f"Error al cargar UFR Parity Algs: {e}")
        return None

def obtener_sets(pares_validos):
    return list(pares_validos.keys())

def mostrar_algoritmo(algoritmos, letras, label_algoritmo):
    try:
        algoritmo = algoritmos.loc[letras[1], letras[0]]
        print(f"Algoritmo encontrado para: {letras[0]} y {letras[1]} - {algoritmo}")
        if pd.isna(algoritmo):
            label_algoritmo.config(text="Algoritmo no disponible")
        else:
            label_algoritmo.config(text=algoritmo)
    except KeyError:
        label_algoritmo.config(text="Par no encontrado en el archivo.")
        print(f"Error: Par {letras[0]} y {letras[1]} no encontrado.")

def obtener_palabra_asociada(pairs, letras):
    try:
        palabra = pairs.loc[letras[1], letras[0]]
        return palabra if pd.notna(palabra) else "Sin palabra asociada"
    except KeyError:
        return "Sin palabra asociada"

def siguiente_par_combinado(todos_pares, remaining_pares, algoritmos, pairs, label_letras, label_palabra, label_algoritmo):
    if not remaining_pares:
        label_letras.config(text="¡Felicidades, terminaste con todos los sets!")
        label_palabra.config(text="")
        label_algoritmo.config(text="")
        return None

    letras = random.choice(remaining_pares)
    remaining_pares.remove(letras)
    print(f"Par generado: {letras}")
    label_letras.config(text=f"Las letras son: {letras[0]} y {letras[1]}")
    palabra = obtener_palabra_asociada(pairs, letras)
    label_palabra.config(text=f"Palabra asociada: {palabra}")
    label_algoritmo.config(text="")
    return letras

def iniciar_practica_combinada(algoritmos, pairs, todos_pares, ventana_set, sets_completados):
    ventana_set.destroy()

    nueva_ventana = tk.Toplevel()
    nueva_ventana.title("Práctica de Algoritmos (Múltiples Sets)")
    nueva_ventana.geometry("600x500")
    nueva_ventana.configure(bg='lightyellow')

    boton_back = tk.Button(nueva_ventana, text="← Volver", font=("Arial", 10),
                           bg='white', fg='black',
                           command=lambda: nueva_ventana.destroy())
    boton_back.pack(anchor='nw', padx=10, pady=10)

    label_letras = tk.Label(nueva_ventana, text="Las letras son: ", font=("Arial", 14), bg='lightyellow', fg='darkblue')
    label_letras.pack(pady=10)

    label_palabra = tk.Label(nueva_ventana, text="Palabra asociada: ", font=("Arial", 14), bg='lightyellow', fg='darkblue')
    label_palabra.pack(pady=10)

    label_algoritmo = tk.Label(nueva_ventana, text="Algoritmo: ", font=("Arial", 14), bg='lightyellow', fg='darkblue')
    label_algoritmo.pack(pady=20)

    total_pares = len(todos_pares)
    counter = [0]

    label_counter = tk.Label(nueva_ventana, text=f"{counter[0]}/{total_pares}", font=("Arial", 14), bg='lightyellow', fg='darkblue')
    label_counter.pack(pady=10)

    tiempo_transcurrido = [0]
    cronometro_corriendo = [False]

    label_cronometro = tk.Label(nueva_ventana, text="Tiempo: 00:00", font=("Arial", 14), bg='lightyellow', fg='darkblue')
    label_cronometro.pack(pady=10)

    def actualizar_cronometro():
        if cronometro_corriendo[0]:
            tiempo_transcurrido[0] += 1
            minutos = tiempo_transcurrido[0] // 60
            segundos = tiempo_transcurrido[0] % 60
            label_cronometro.config(text=f"Tiempo: {minutos:02d}:{segundos:02d}")
            nueva_ventana.after(1000, actualizar_cronometro)

    def iniciar_cronometro():
        if not cronometro_corriendo[0]:
            cronometro_corriendo[0] = True
            actualizar_cronometro()

    def detener_cronometro():
        cronometro_corriendo[0] = False

    letras_actual = [None]
    remaining_pares = list(todos_pares)
    algoritmo_mostrado = [False]

    def actualizar_letras(aumentar_contador=True):
        letras_actual[0] = siguiente_par_combinado(todos_pares, remaining_pares, algoritmos, pairs, label_letras, label_palabra, label_algoritmo)
        if letras_actual[0] is not None:
            if aumentar_contador:
                counter[0] += 1
                label_counter.config(text=f"{counter[0]}/{total_pares}")

    actualizar_letras()

    def tecla_presionada(event):
        if letras_actual[0] is None:
            return
        if event.keysym == 'Right':
            actualizar_letras(aumentar_contador=True)
            algoritmo_mostrado[0] = False
            if not remaining_pares and cronometro_corriendo[0]:
                detener_cronometro()
                tiempo = tiempo_transcurrido[0]
                minutos = tiempo // 60
                segundos = tiempo % 60
                if len(sets_completados) == 1:
                    sets_text = f"el set {sets_completados[0]}"
                else:
                    sets_list = ', '.join(sets_completados)
                    sets_text = f"los sets {sets_list}"
                messagebox.showinfo("Completado", f"¡Felicidades, terminaste con {sets_text}!\nTiempo: {minutos:02d}:{segundos:02d}")
        elif event.keysym == 'Return':
            if not algoritmo_mostrado[0]:
                mostrar_algoritmo(algoritmos, letras_actual[0], label_algoritmo)
                algoritmo_mostrado[0] = True
            else:
                remaining_pares.append(letras_actual[0])
                actualizar_letras(aumentar_contador=False)
                algoritmo_mostrado[0] = False

    nueva_ventana.bind("<Right>", tecla_presionada)
    nueva_ventana.bind("<Return>", tecla_presionada)

    # Agregar botón para iniciar el cronómetro manualmente
    boton_iniciar_cronometro = tk.Button(nueva_ventana, text="Iniciar Cronómetro", font=("Arial", 12),
                                         bg='green', fg='white', command=iniciar_cronometro)
    boton_iniciar_cronometro.pack(pady=10)

def elegir_tipo_algoritmo(parent, algoritmos_dict, pairs_dict, pares_validos_dict):
    def iniciar(tipo, sets_seleccionados, ventana_set):
        if not sets_seleccionados:
            messagebox.showinfo("Información", "No has seleccionado ningún set.")
            return

        algoritmos = algoritmos_dict[tipo]
        pairs = pairs_dict[tipo]
        pares_validos = pares_validos_dict[tipo]

        # Crear una lista con todos los pares de todos los sets seleccionados
        todos_pares = []
        for set_letra in sets_seleccionados:
            if set_letra in pares_validos:
                for segunda_letra in pares_validos[set_letra]:
                    todos_pares.append((set_letra, segunda_letra))

        # Ahora llamamos a la función que inicia la práctica con pares combinados
        iniciar_practica_combinada(algoritmos, pairs, todos_pares, ventana_set, sets_seleccionados)

    def crear_ventana_set(tipo):
        ventana_set = tk.Toplevel(parent)
        ventana_set.title(f"Selecciona sets para {tipo}")
        ventana_set.geometry("800x600")
        ventana_set.configure(bg='lightblue')  # Color de fondo de la ventana de selección

        boton_back = tk.Button(ventana_set, text="← Volver", font=("Arial", 12),
                               bg='white', fg='black',  # Colores del botón
                               command=lambda: ventana_set.destroy())
        boton_back.pack(anchor='nw', padx=10, pady=10)

        label_sets = tk.Label(ventana_set, text="Selecciona uno o más sets de letras:", font=("Arial", 14),
                              bg='lightblue', fg='darkblue')
        label_sets.pack(pady=20)

        frame_checkboxes = tk.Frame(ventana_set, bg='lightblue')
        frame_checkboxes.pack(pady=10, padx=10)

        sets = obtener_sets(pares_validos_dict[tipo])
        if not sets:
            tk.Label(ventana_set, text="No hay sets disponibles.", font=("Arial", 12), bg='lightblue', fg='red').pack()
            return

        variables_checks = {}
        # Definir el número de columnas para la cuadrícula
        num_columnas = 3  # Puedes ajustar este valor según tus preferencias

        for index, set_letra in enumerate(sets):
            var = tk.IntVar()
            chk = tk.Checkbutton(frame_checkboxes, text=set_letra, variable=var, font=("Arial", 12),
                                 bg='lightblue', fg='black')
            # Calcular la fila y columna para cada checkbox
            fila = index // num_columnas
            columna = index % num_columnas
            chk.grid(row=fila, column=columna, sticky='w', padx=10, pady=5)
            variables_checks[set_letra] = var

        boton_confirmar = tk.Button(
            ventana_set,
            text="Iniciar Práctica",
            font=("Arial", 12),
            bg='green', fg='white',  # Colores del botón
            command=lambda: iniciar(
                tipo, 
                [set_letra for set_letra, var in variables_checks.items() if var.get() == 1],
                ventana_set  # Pasar ventana_set aquí
            )
        )
        boton_confirmar.pack(pady=20)

    def iniciar_tipo(tipo):
        crear_ventana_set(tipo)

    frame_tipo = tk.Frame(parent, bg='lightblue')  # Color de fondo del frame
    frame_tipo.pack(pady=20, padx=20, fill='both', expand=True)

    label = tk.Label(frame_tipo, text="¿Qué tipo de algoritmo deseas practicar?", font=("Arial", 14),
                     bg='lightblue', fg='darkblue')
    label.pack(pady=20)

    boton_uf = tk.Button(frame_tipo, text="Aristas (UF)", font=("Arial", 12), width=15,
                         bg='blue', fg='white',  # Colores del botón
                         command=lambda: iniciar_tipo("UF"))
    boton_uf.pack(pady=10)

    boton_ufr = tk.Button(frame_tipo, text="Esquinas (UFR)", font=("Arial", 12), width=15,
                          bg='blue', fg='white',  # Colores del botón
                          command=lambda: iniciar_tipo("UFR"))
    boton_ufr.pack(pady=10)

def agregar_seccion_pares(parent, algoritmos_UF, pairs_UF, algoritmos_UFR, pairs_UFR, parity_UFR):
    frame_pares = tk.Frame(parent, bg='lightgreen')  # Color de fondo del frame
    frame_pares.pack(pady=20, padx=20, fill='both', expand=True)
    
    label_pares = tk.Label(frame_pares, text="Ingresar Pares de Esquinas y Aristas", font=("Arial", 16),
                           bg='lightgreen', fg='darkgreen')
    label_pares.pack(pady=10)

    frame_esquinas = tk.LabelFrame(frame_pares, text="Esquinas (UFR)", font=("Arial", 12),
                                   bg='lightgreen', fg='darkgreen')
    frame_esquinas.pack(pady=10, padx=10, fill='both', expand=True)

    label_esquinas = tk.Label(frame_esquinas, text="Ingresa pares de letras (Ej: gpnp para [gp,np]), si es impar la última letra es paridad:", font=("Arial", 12),
                              bg='lightgreen', fg='black')
    label_esquinas.pack(pady=5)

    entry_esquinas = tk.Entry(frame_esquinas, width=50, font=("Arial", 12), bg='white', fg='black')
    entry_esquinas.pack(pady=5)

    frame_aristas = tk.LabelFrame(frame_pares, text="Aristas (UF)", font=("Arial", 12),
                                  bg='lightgreen', fg='darkgreen')
    frame_aristas.pack(pady=10, padx=10, fill='both', expand=True)

    label_aristas = tk.Label(frame_aristas, text="Ingresa pares de letras (Ej: efgh para [ef,gh]):", font=("Arial", 12),
                             bg='lightgreen', fg='black')
    label_aristas.pack(pady=5)

    entry_aristas = tk.Entry(frame_aristas, width=50, font=("Arial", 12), bg='white', fg='black')
    entry_aristas.pack(pady=5)

    frame_resultados = tk.Frame(frame_pares, bg='lightgreen')
    frame_resultados.pack(pady=10, padx=10, fill='both', expand=True)

    text_resultados = tk.Text(frame_resultados, width=80, height=15, font=("Arial", 12),
                              bg='white', fg='black')  # Colores del widget de texto
    text_resultados.pack()

    def procesar_pares(esquinas, aristas, algoritmos_UFR, pairs_UFR, algoritmos_UF, pairs_UF, parity_UFR):
        text_resultados.delete(1.0, tk.END)

        resultados = []

        def obtener_pares_y_paridad(cadena):
            cadena = cadena.strip().upper()
            if len(cadena) == 0:
                return [], None
            if len(cadena) % 2 != 0:
                paridad_letra = cadena[-1]
                cadena_pares = cadena[:-1]
                if len(cadena_pares) % 2 != 0:
                    messagebox.showwarning("Formato inválido", f"La cadena '{cadena}' es impar y la parte sin la última letra no es par.")
                    return None, None
                pares = [cadena_pares[i:i+2] for i in range(0, len(cadena_pares), 2)]
                return pares, paridad_letra
            else:
                pares = [cadena[i:i+2] for i in range(0, len(cadena), 2)]
                return pares, None

        # Primero Aristas (UF)
        pares_aristas, paridad_aristas = obtener_pares_y_paridad(aristas)
        if pares_aristas is None:
            return
        if len(pares_aristas) > 0:
            resultados.append("** Algoritmos para Aristas (UF) **\n")
            for par in pares_aristas:
                if len(par) != 2:
                    resultados.append(f"Par inválido: {par}\n")
                    continue
                try:
                    algoritmo = algoritmos_UF.loc[par[1], par[0]]
                    if pd.isna(algoritmo):
                        resultados.append(f"{par}: Algoritmo no disponible\n")
                    else:
                        resultados.append(f"{par}: {algoritmo}\n")
                except KeyError:
                    resultados.append(f"{par}: Par no encontrado en el archivo\n")

        if paridad_aristas is not None:
            # Si ocurre paridad en aristas es un caso no solicitado.
            resultados.append("\nParidad en Aristas no soportada.\n")

        # Luego Esquinas (UFR)
        pares_esquinas, paridad_esquina = obtener_pares_y_paridad(esquinas)
        if pares_esquinas is None:
            return
        if len(pares_esquinas) > 0:
            resultados.append("\n** Algoritmos para Esquinas (UFR) **\n")
            for par in pares_esquinas:
                if len(par) != 2:
                    resultados.append(f"Par inválido: {par}\n")
                    continue
                try:
                    algoritmo = algoritmos_UFR.loc[par[1], par[0]]
                    if pd.isna(algoritmo):
                        resultados.append(f"{par}: Algoritmo no disponible\n")
                    else:
                        resultados.append(f"{par}: {algoritmo}\n")
                except KeyError:
                    resultados.append(f"{par}: Par no encontrado en el archivo\n")

        # Si hay paridad en UFR
        if paridad_esquina is not None:
            if paridad_esquina in parity_UFR.index:
                algoritmo_paridad = parity_UFR.loc[paridad_esquina, "Main Alg"]
                resultados.append("\n** Algoritmos de Paridad (UFR) **\n")
                if pd.isna(algoritmo_paridad):
                    resultados.append(f"{paridad_esquina}: Algoritmo de paridad no disponible\n")
                else:
                    resultados.append(f"{paridad_esquina}: {algoritmo_paridad}\n")
            else:
                resultados.append("\n** Algoritmos de Paridad (UFR) **\n")
                resultados.append(f"{paridad_esquina}: Sticker de paridad no encontrado en UFR Parity Algs\n")

        if resultados:
            text_resultados.insert(tk.END, "".join(resultados))
        else:
            messagebox.showinfo("Información", "No se ingresaron pares para procesar.")

    boton_procesar = tk.Button(frame_pares, text="Mostrar Algoritmos", font=("Arial", 12),
                               bg='purple', fg='white',  # Colores del botón
                               command=lambda: procesar_pares(entry_esquinas.get(), entry_aristas.get(),
                                                              algoritmos_UFR, pairs_UFR,
                                                              algoritmos_UF, pairs_UF, parity_UFR))
    boton_procesar.pack(pady=10)

    # Permitir presionar Enter en los campos de entrada para procesar los pares
    entry_esquinas.bind("<Return>", lambda event: procesar_pares(entry_esquinas.get(), entry_aristas.get(),
                                                                algoritmos_UFR, pairs_UFR,
                                                                algoritmos_UF, pairs_UF, parity_UFR))

def main():
    archivo = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'algoritmos.xlsx')
    
    if not os.path.exists(archivo):
        messagebox.showerror("Error", f"No se encontró el archivo Excel en la ruta especificada:\n{archivo}")
        return

    hoja_pairs = 'Letter Pairs'

    # Cargar datos para UF (Aristas)
    algoritmos_UF, pairs_UF, pares_validos_UF = cargar_algoritmos(archivo, "UF", hoja_pairs)
    if algoritmos_UF is None or pairs_UF is None:
        return

    # Cargar datos para UFR (Esquinas)
    algoritmos_UFR, pairs_UFR, pares_validos_UFR = cargar_algoritmos(archivo, "UFR", hoja_pairs)
    if algoritmos_UFR is None or pairs_UFR is None:
        return

    # Cargar datos de paridad UFR
    parity_UFR = cargar_paridad_ufr(archivo)
    if parity_UFR is None:
        return

    root = tk.Tk()
    root.title("Aplicación de Algoritmos para Cubo 3 Style")
    root.geometry("800x600")
    root.configure(bg='lightblue')  # Color de fondo de la ventana principal

    notebook = ttk.Notebook(root)
    notebook.pack(expand=True, fill='both')

    # Pestaña 1: Practicar Algoritmos
    frame_practicar = tk.Frame(notebook, bg='lightblue')  # Color de fondo del frame
    notebook.add(frame_practicar, text="Practicar Algoritmos")

    elegir_tipo_algoritmo(frame_practicar, 
                          {"UF": algoritmos_UF, "UFR": algoritmos_UFR}, 
                          {"UF": pairs_UF, "UFR": pairs_UFR}, 
                          {"UF": pares_validos_UF, "UFR": pares_validos_UFR})

    # Pestaña 2: Ingresar Pares
    frame_pares = tk.Frame(notebook, bg='lightgreen')  # Color de fondo del frame
    notebook.add(frame_pares, text="Ingresar Pares")

    agregar_seccion_pares(frame_pares, algoritmos_UF, pairs_UF, algoritmos_UFR, pairs_UFR, parity_UFR)

    def cerrar_app():
        root.destroy()

    root.protocol("WM_DELETE_WINDOW", cerrar_app)
    root.mainloop()

if __name__ == "__main__":
    main()
