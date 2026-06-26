from pydantic import BaseModel, Field

class AnalisisCV(BaseModel):
    """Modelo de datos para el analizis completo de un CV"""

    nombre_candidato: str = Field(description="Nombre del candidato extraído del CV.")
    experiencia_años: int = Field(description="Años de experiencia labora relevante.")
    habilidades_clave: list[str] = Field(description="Lista de las 5-7 habilidades tecnicas mas relevantes para el puesto.")
    habilidades_presentes: list[str] = Field(default_factory=list, description="Habilidades solicitadas para el puesto que si aparecen en el CV del candidato.")
    habilidades_faltantes: list[str] = Field(default_factory=list, description="Habilidades solicitadas para el puesto que no aparecen en el CV del candidato.")
    educacion: str = Field(description="Nivel educativo más alto y especializacion principal.")
    experiencia_relevante: str = Field(description="Resumen conciso de la experiencia mas relevante para el puesto especifico.")
    fortalezas: list[str] = Field(description="3-5 principales fortalezas del candidato basadas en su perfil.")
    areas_mejorar: list[str] = Field(description="2-4 áreas donde el candidato podria desarrollarse o mejorar.")
    porcentaje_ajuste: int = Field(description="Porcentaje de ajuste al puesto (0-100) basado en la experiencia, habilidades y formación.", ge=0, le=100)