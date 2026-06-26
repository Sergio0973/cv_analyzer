import traceback

from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from models.cv_model import AnalisisCV
from prompts.cv_prompts import crear_sistema_prompts

load_dotenv()

def crear_evaluador_cv():
    modelo_base = ChatOpenAI(
        model_name="gpt-4o-mini",
        temperature=0.2,
    )

    modelo_estructurado = modelo_base.with_structured_output(AnalisisCV)
    chat_prompt = crear_sistema_prompts()
    cadena_evaluacion = chat_prompt | modelo_estructurado

    return cadena_evaluacion

def evaluar_candidato(texto_cv: str, descripcion_puesto: str) -> AnalisisCV:
    try:
        cadena_evaluacion = crear_evaluador_cv()
        resultado = cadena_evaluacion.invoke({
            "texto_cv": texto_cv,
            "descripcion_puesto": descripcion_puesto
        })

        return resultado

    except Exception as e:
        print("Error al evaluar candidato:")
        traceback.print_exc()

        return AnalisisCV(
            nombre_candidato="Error en procesamiento",
            experiencia_años=0,
            habilidades_clave=["Error al procesar el CV"],
            habilidades_presentes=[],
            habilidades_faltantes=[],
            educacion="No se puede determinar",
            experiencia_relevante="Error durante el analisis.",
            fortalezas=["Requiere revision manual del CV"],
            areas_mejorar=["verificar el formato y legibilidad del PDF"],
            porcentaje_ajuste=0,
        )
