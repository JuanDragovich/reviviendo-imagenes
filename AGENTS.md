# reviviendo-imagenes — contexto para agentes

## Qué es
App personal de Juan: el usuario escribe un prompt y la app genera un video
con Replicate (FastAPI en el backend, Supabase para datos). Nada más:
sin subida de fotos, sin colorización, sin funciones nuevas sin pedirlas.

## Decisiones tomadas (no revertir sin preguntar)
- **Simulación solo ante 402.** Si Replicate responde 402 (sin crédito),
  se devuelve un video de ejemplo local. Cualquier otro error (401, 503,
  504, etc.) tiene que verse como error, nunca taparse con el fallback.
  Esto es intencional: no sugieras simular ante otros códigos.
- **No pagar Replicate.** Juan no quiere cargar crédito. Todo se prueba
  en modo simulado.
- **La lógica vive en el backend**, en `backend/app/services/replicate_service.py`,
  no en el frontend.
- **Sin hardcode duplicado:** rutas y constantes se centralizan en un
  solo lugar y se importan.

## Cómo trabajar en este repo
- Un cambio por vez, el más chico que resuelva el pedido.
- Si el código está roto, primero arreglarlo; la explicación va después.
- No inventes parámetros de librerías: si no estás seguro de que un
  parámetro existe (ej. en `replicate.Client`), decilo en vez de sugerirlo.
- En revisiones de código, distinguí observaciones reales de este
  proyecto de recomendaciones genéricas de checklist. Si una sugerencia
  contradice una decisión de arriba, señalalo.
- El token `REPLICATE_API_TOKEN` sale del entorno (`.env`, fuera de Git).
  Nunca lo imprimas ni lo pegues en código o logs.

## Dato útil para depurar
Si aparece un 401 inesperado, lo primero a revisar es que el `.env`
se esté cargando (directorio de trabajo), antes de tocar el código.
