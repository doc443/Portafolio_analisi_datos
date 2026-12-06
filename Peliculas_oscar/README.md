# Proyecto 1: Limpieza y enriquecimiento de datos (Premios Óscar)

## Objetivo del proyecto
Extraer, limpiar y unificar información de películas nominadas al Óscar a partir de múltiples fuentes web, construyendo una base de datos relacional confiable y lista para el análisis.

## Preguntas clave de calidad y negocio
Estas son las preguntas guía que resolveré durante el proceso de limpieza y modelado:

1. **Coincidencia de registros:** ¿Cómo nos aseguramos de no mezclar películas distintas con el mismo nombre, ni perder aquellas cuyo título en español en Wikipedia difiere del título original en inglés?
2. **Estandarización financiera:** Algunas cifras aparecen como `"$15 millones"`, otras como `"$15,000,000"` o incluyen símbolos y notas al pie. ¿Cómo convertimos estos textos en números consistentes para calcular sumas y promedios sin errores?
3. **Manejo de datos faltantes:** En películas antiguas suelen faltar datos de presupuesto o taquilla. ¿Qué criterio aplicamos (mantener como nulo, imputar o excluir) para evitar distorsionar los promedios generales?
4. **Control de duplicidad en categorías:** Si una película pertenece a varios géneros (ej. *Drama, Acción y Suspenso*), ¿cómo estructuramos las tablas para analizar ganancias por género sin contar su recaudación tres veces?
5. **Auditoría y trazabilidad:** ¿Qué controles implementamos para garantizar que los datos traídos desde la segunda fuente correspondan exactamente a cada película y no se hayan desalineado durante el cruce?
