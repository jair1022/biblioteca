# Comparativo: Testing Manual vs Automatizado (Pytest)

**Contexto:** Sistema de Gestión de Biblioteca con 21 pruebas automatizadas y cobertura ≥80%.

## Tiempo y esfuerzo
- **Manual:** 30–45 min por ciclo de prueba completo (alta repetición, propenso a omisiones).
- **Automatizado:** 5–10 s por corrida local (`pytest`), integrable a CI/CD.

## Confiabilidad
- **Manual:** Depende del criterio humano; fácil olvidar casos límite.
- **Automatizado:** Casos repetibles y versionados; evita regresiones.

## Mantenibilidad
- **Manual:** La “documentación viva” depende de memorias o documentos externos.
- **Automatizado:** Los tests son especificaciones ejecutables; facilitan refactors.

## Cobertura
- **Manual:** Difícil medir objetivamente.
- **Automatizado:** Métrica exacta con `pytest-cov` y reporte HTML.

## Conclusión
La automatización reduce tiempos, mejora la calidad y documenta el comportamiento. Manual sigue siendo útil para pruebas exploratorias y UX, pero la base debe ser automatizada.
