import tkinter as tk
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import linear_kernel

# Cargar datos
df = pd.read_csv("netflixData.csv")
df = df.fillna('')

# Preprocesar datos: Combinar características relevantes en una sola columna
def combinar_caracteristicas(x):
    return f"{x['Director']} {x['Cast']} {x['Genres']} {x['Description']}"

df['Caracteristicas'] = df.apply(combinar_caracteristicas, axis=1)

# Vectorizar características
tfidf = TfidfVectorizer(stop_words='english')
tfidf_matrix = tfidf.fit_transform(df['Caracteristicas'])

# Función de recomendación
def recomendar(titulo, n=5):
    # Coincidencia parcial y sin distinguir mayúsculas
    idx = df[df['Title'].str.lower().str.contains(titulo.lower())].index
    if len(idx) == 0:
        return ["No se encontró ese título en la base de datos."]
    idx = idx[0]
    cosine_sim = linear_kernel(tfidf_matrix[idx], tfidf_matrix).flatten()
    indices = cosine_sim.argsort()[-n-1:-1][::-1]
    return df['Title'].iloc[indices].tolist()

# Interfaz gráfica
def buscar_recomendaciones():
    titulo = entrada.get()
    recomendaciones = recomendar(titulo)
    resultado.set("\n".join(recomendaciones))

ventana = tk.Tk()
ventana.title("Recomendador de Netflix")
ventana.geometry("500x350")

tk.Label(ventana, text="Introduce una película o serie que te haya gustado:", font=("Arial", 12)).pack(pady=10)
entrada = tk.Entry(ventana, width=40, font=("Arial", 12))
entrada.pack(pady=5)

tk.Button(ventana, text="Recomendar", command=buscar_recomendaciones, font=("Arial", 12)).pack(pady=10)

resultado = tk.StringVar()
tk.Label(ventana, textvariable=resultado, font=("Arial", 12), fg="blue", wraplength=450, justify="left").pack(pady=10)

ventana.mainloop()
