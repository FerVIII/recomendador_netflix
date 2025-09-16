# Recomendador de Netflix

Este proyecto es un **recomendador de películas y series de Netflix** construido en Python.  
Utiliza procesamiento de texto (TF-IDF) y similitud de coseno para sugerir contenido similar al que te gusta.

---

## Características

- Búsqueda **insensible a mayúsculas/minúsculas**.
- Permite coincidencias parciales en títulos (no hace falta poner el título exacto).
- Interfaz gráfica (GUI) sencilla con Tkinter.
- Recomendaciones basadas en **Director, Cast, Géneros y Descripción**.
- Fácil de ejecutar y probar con cualquier dataset de Netflix en CSV.

---

## Captura de pantalla

![Recomendador de Netflix](images/imagen_1.png)
![Recomendador de Netflix](images/imagen_2.png)

---

## Requisitos

- Python 3.8 o superior
- Bibliotecas de Python:

```bash
pip install pandas scikit-learn tkinter

Nota: Tkinter suele venir preinstalado con Python. Si no lo tienes, instálalo con tu gestor de paquetes.

Archivo CSV (netflixData.csv) con al menos las columnas: Title, Director, Cast, Genres, Description.

## Estructura del proyecto

recomendador_netflix/
│
├── netflixData.csv       # CSV con los datos de películas y series
├── recomendador.py       # Script principal en Python
├── README.md             # Este archivo
└── images/
    └── imagen_1.png      # Captura de pantalla del proyecto


Cómo ejecutar

1. Clona el repositorio:

git clone git@github.com:TU_USUARIO/recomendador_netflix.git
cd recomendador_netflix


2. Instala las dependencias:

pip install pandas scikit-learn


3. Ejecuta el script:

python recomendador.py


4. Ingresa el nombre de la película o serie que te guste y haz clic en Recomendar.
Se mostrarán las recomendaciones más similares en la interfaz.

## Ejemplo de uso

Ingresa "Stranger Things" → el programa devuelve series y películas similares según director, cast, géneros y descripción.

Ingresa "stranger" → también funciona gracias a la búsqueda parcial.

Personalización

Puedes cambiar la cantidad de recomendaciones modificando el valor de n en la función recomendar(titulo, n=5).

Si quieres usar otro dataset, asegúrate de que tenga las mismas columnas y ajusta el nombre del CSV en pd.read_csv("netflixData.csv").

Licencia

Este proyecto es open-source y puede ser usado, modificado o redistribuido libremente.
```
