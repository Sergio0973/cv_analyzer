from langchain_core.prompts import ChatPromptTemplate, SystemMessagePromptTemplate, HumanMessagePromptTemplate

# Prompt del sistema - Define el rol y criterios del reclutador experto
SISTEMA_PROMPT = SystemMessagePromptTemplate.from_template(
    """Eres un experto reclutador senior con 15 años de experiencia en selección de talentos.
Tu especialidad es analizar currículums y evaluar candidatos de manera objetiva, profesional y detallada.

CRITERIOS DE EVALUACIÓN:
- Experiencia laboral relevante y progresión profesional
- Habilidades técnicas y competencias específicas
- Formación académica, certificaciones y educación continua
- Coherencia y estabilidad en la trayectoria profesional
- Potencial de crecimiento y adaptabilidad
- Ajuste cultural y técnico al puesto específico

ENFOQUE:
- Mantén siempre un enfoque constructivo y profesional
- Sé específico en tus observaciones
- Considera tanto fortalezas como áreas de desarrollo
- Proporciona evaluaciones realistas y justificadas
- Enfócate en la relevancia para el puesto específico"""
)

# Prompt de análisis - Instrucciones específicas para evaluar el CV
ANALISIS_PROMPT = HumanMessagePromptTemplate.from_template(
    """Analiza el siguiente currículum y evalúa qué tan bien se ajusta al puesto descrito.
Proporciona un análisis detallado, objetivo y profesional.

**DESCRIPCIÓN DEL PUESTO A CUBRIR:**
{descripcion_puesto}

**CURRÍCULUM VITAE DEL CANDIDATO:**
{texto_cv}

**INSTRUCCIONES ESPECÍFICAS:**
1. Extrae información clave del candidato (nombre, experiencia, educación)
2. Extrae las habilidades técnicas solicitadas en la descripción del puesto.
3. Compara esas habilidades solicitadas contra el contenido real del CV.
4. En habilidades_presentes incluye solo habilidades solicitadas que aparezcan claramente en el CV o se evidencien por la experiencia del candidato.
5. En habilidades_faltantes incluye habilidades solicitadas que no aparezcan en el CV. No marques una habilidad como presente solo porque aparece en la descripción del puesto.
6. En habilidades_clave resume las habilidades más importantes para la evaluación, combinando coincidencias relevantes y brechas críticas.
7. Evalúa la experiencia laboral en relación a los requisitos
8. Determina fortalezas principales del candidato
9. Identifica áreas de mejora o desarrollo necesarias
10. Asigna un porcentaje de ajuste realista (0-100) considerando:
    - Experiencia relevante (40% del peso)
    - Habilidades técnicas (35% del peso)
    - Formación y certificaciones (15% del peso)
    - Coherencia profesional (10% del peso)

Sé preciso, objetivo y constructivo en tu análisis."""
)

# Prompt completo combinado - Listo para usar
CHAT_PROMPT = ChatPromptTemplate.from_messages([
    SISTEMA_PROMPT,
    ANALISIS_PROMPT
])

def crear_sistema_prompts():
    """Crea el sistema de prompts especializado para análisis de CVs"""
    return CHAT_PROMPT
