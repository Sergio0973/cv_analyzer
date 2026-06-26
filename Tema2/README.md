# Tema 2 - Analizador de CV con IA

## Descripcion

Este proyecto implementa una aplicacion web con Streamlit para analizar hojas de vida en formato PDF y comparar el perfil del candidato contra una descripcion de puesto.

La aplicacion extrae el texto del CV, envia la informacion a un modelo de IA y muestra un analisis estructurado con porcentaje de ajuste, experiencia relevante, habilidades tecnicas, fortalezas y areas de mejora.

## Funcionalidades principales

- Carga de hojas de vida en formato PDF.
- Extraccion automatica del texto del documento.
- Analisis del candidato usando IA.
- Evaluacion del porcentaje de ajuste al puesto.
- Comparacion entre habilidades solicitadas y habilidades presentes en el CV.
- Visualizacion de habilidades encontradas en verde.
- Visualizacion de habilidades faltantes en rojo.
- Presentacion estructurada de resultados en una interfaz web.

## Estructura del proyecto

```text
Tema2/
+-- app.py
+-- models/
|   +-- cv_model.py
+-- prompts/
|   +-- cv_prompts.py
+-- services/
|   +-- cv_evaluator.py
|   +-- pdf_processor.py
+-- ui/
    +-- streamlit_ui.py
```

## Descripcion de archivos

`app.py`  
Punto de entrada de la aplicacion. Ejecuta la interfaz principal de Streamlit.

`models/cv_model.py`  
Define el modelo `AnalisisCV` con la estructura esperada del analisis: nombre, experiencia, habilidades, educacion, fortalezas, areas de mejora y porcentaje de ajuste.

`prompts/cv_prompts.py`  
Contiene los prompts usados para guiar al modelo de IA durante la evaluacion del CV.

`services/pdf_processor.py`  
Extrae el texto del archivo PDF cargado por el usuario.

`services/cv_evaluator.py`  
Crea la cadena de evaluacion con LangChain, conecta con OpenAI y devuelve el resultado estructurado.

`ui/streamlit_ui.py`  
Contiene la interfaz visual de Streamlit: carga de archivo, descripcion del puesto y presentacion de resultados.

## Requisitos

Se recomienda usar Python 3.11 o superior.

Dependencias principales:

```text
streamlit
pydantic
PyPDF2
langchain-openai
langchain-core
python-dotenv
```

## Instalacion

Desde la carpeta del proyecto, instala las dependencias:

```powershell
python -m pip install streamlit pydantic PyPDF2 langchain-openai langchain-core python-dotenv
```

## Configuracion

La aplicacion necesita una API key de OpenAI para realizar el analisis con IA.

Puedes configurarla como variable de entorno:

```powershell
$env:OPENAI_API_KEY="tu_api_key_aqui"
```

Tambien puedes usar un archivo `.env` en la raiz del proyecto:

```text
OPENAI_API_KEY=tu_api_key_aqui
```

No subas el archivo `.env` a GitHub, ya que puede contener credenciales privadas.

## Ejecucion

Entra a la carpeta `Tema2`:

```powershell
cd C:\Users\sergi\OneDrive\Escritorio\cv_analyzer\Tema2
```

Ejecuta la aplicacion:

```powershell
streamlit run .\app.py
```

Si el comando `streamlit` no esta disponible, usa:

```powershell
python -m streamlit run .\app.py
```

Luego abre la URL local que muestra la terminal, normalmente:

```text
http://localhost:8501
```

## Flujo de uso

1. Sube una hoja de vida en formato PDF.
2. Escribe o pega la descripcion del puesto.
3. Haz clic en `Analizar Candidato`.
4. Revisa el porcentaje de ajuste y el analisis generado.
5. Verifica las habilidades tecnicas:
   - Verde: habilidades solicitadas que aparecen en el CV.
   - Rojo: habilidades solicitadas que no aparecen en el CV.

## Notas importantes

- El PDF debe contener texto seleccionable. Si el PDF es una imagen escaneada, la extraccion puede fallar.
- El analisis depende de una API key valida de OpenAI.
- Si falta la API key o ocurre un error con el modelo, la aplicacion mostrara un resultado de error controlado.
- No se deben subir credenciales, tokens, archivos `.env` ni carpetas `__pycache__` al repositorio.

## Tema

**Tema 2: Construccion de una aplicacion con IA para evaluar hojas de vida frente a una descripcion de puesto.**
