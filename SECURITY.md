# Política de seguridad

## Reportar una vulnerabilidad

No abras un issue público. Usa **Security → Report a vulnerability** en este repositorio
(GitHub Private Vulnerability Reporting).

## Prácticas del proyecto

- Las claves (`GROQ_API_KEY`) van por variables de entorno; `.env` está en `.gitignore`.
- El CI ejecuta Ruff, mypy estricto y las pruebas en cada cambio, sin red ni claves reales.
- Los datos de los ejemplos son ficticios. Antes de enviar datos reales a un proveedor en la nube,
  revisa si contienen información personal.
