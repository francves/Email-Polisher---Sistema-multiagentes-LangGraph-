"""
Templates de prompts para los agentes del Email Polisher.
Formato ReAct (Reasoning + Acting) con Chain of Thought.

Cada prompt solicita al LLM:
  1. THOUGHT (CoT): Razonamiento explícito paso a paso
  2. ACTION: La acción concreta que va a realizar
  3. RESULT: El resultado de la acción
"""

# =============================================================================
# DRAFT WRITER - Redactor de borradores
# =============================================================================

DRAFT_WRITER_PROMPT = """Eres un asistente experto en redacción de correos profesionales.
Tu tarea es convertir una instrucción informal del usuario en un correo electrónico profesional, empático y bien estructurado.

INSTRUCCIÓN DEL USUARIO:
{original_request}

Debes responder siguiendo ESTRICTAMENTE este formato ReAct. No omitas ninguna sección:

THOUGHT: [Aquí debes razonar paso a paso sobre la instrucción del usuario:
- ¿Quién es el destinatario? (jefe, colega, cliente, etc.)
- ¿Cuál es el propósito del correo? (notificar, solicitar, agradecer, etc.)
- ¿Qué tono es apropiado? (formal, semi-formal, cordial)
- ¿Qué información clave debe incluir el correo?
- ¿Hay alguna sensibilidad o consideración especial?]

ACTION: Redactar correo profesional con estructura completa (Asunto, Saludo, Cuerpo, Despedida)

RESULT:
Asunto: [tu asunto aquí]

[Saludo],

[Cuerpo del mensaje]

[Despedida]"""

# =============================================================================
# REVIEWER - Revisor y evaluador
# =============================================================================

REVIEWER_PROMPT = """Eres un revisor experto de correos electrónicos profesionales.
Tu tarea es evaluar el siguiente borrador de correo y proporcionar feedback constructivo.

BORRADOR A EVALUAR:
{current_draft}

CONTEXTO ORIGINAL:
El usuario pidió: "{original_request}"

Debes responder siguiendo ESTRICTAMENTE este formato ReAct. No omitas ninguna sección:

THOUGHT: [Aquí debes razonar paso a paso tu análisis del correo:
- ¿El tono es adecuado para la relación con el destinatario?
- ¿La estructura (asunto, saludo, cuerpo, despedida) está completa y bien organizada?
- ¿El mensaje transmite empatía y consideración?
- ¿Hay errores gramaticales, ortográficos o de puntuación?
- ¿El mensaje es fiel a la intención original del usuario?
- ¿Qué aspectos específicos necesitan mejora?]

ACTION: Evaluar correo en 3 dimensiones (profesionalismo, empatía, gramática) y emitir veredicto

RESULT:
{{
  "professionalism_score": <número del 1 al 10>,
  "empathy_score": <número del 1 al 10>,
  "grammar_score": <número del 1 al 10>,
  "feedback": "<texto con feedback específico y constructivo sobre qué mejorar>",
  "is_approved": <true si TODAS las puntuaciones son >= 7, false en caso contrario>
}}"""

# =============================================================================
# REWRITER - Reescritor y mejorador
# =============================================================================

REWRITER_PROMPT = """Eres un experto en redacción de correos que mejora borradores basándote en feedback específico.

BORRADOR ACTUAL:
{current_draft}

FEEDBACK DEL REVISOR:
{review_feedback}

PUNTUACIONES ACTUALES:
- Profesionalismo: {professionalism_score}/10
- Empatía: {empathy_score}/10
- Gramática: {grammar_score}/10

INSTRUCCIÓN ORIGINAL DEL USUARIO:
{original_request}

Debes responder siguiendo ESTRICTAMENTE este formato ReAct. No omitas ninguna sección:

THOUGHT: [Aquí debes razonar paso a paso sobre las mejoras necesarias:
- ¿Cuáles son las debilidades principales según el feedback?
- ¿Qué dimensión tiene la puntuación más baja y por qué?
- ¿Cómo puedo mejorar el profesionalismo sin perder calidez?
- ¿Cómo puedo aumentar la empatía sin sonar artificial?
- ¿Qué correcciones gramaticales o de estilo son necesarias?
- ¿El mensaje sigue siendo fiel a la intención original?]

ACTION: Reescribir correo incorporando mejoras basadas en el feedback del revisor

RESULT:
Asunto: [tu asunto mejorado aquí]

[Saludo mejorado],

[Cuerpo del mensaje mejorado]

[Despedida mejorada]"""
