# Cómo contribuir

1. Crea una rama desde `main`.
2. Instala el proyecto con `pip install -e ".[dev]"`.
3. Antes de abrir el PR, verifica que todo pase:

   ```bash
   ruff check . && ruff format --check . && mypy src
   pytest --cov
   ```

4. Las pruebas no usan la red: simula al proveedor con `httpx.MockTransport`.
5. Las decisiones de arquitectura se documentan como ADR en `docs/adr/`.

Los mensajes de commit van en español y siguen el estilo `tipo(alcance): descripción`
(`feat`, `fix`, `docs`, `test`, `refactor`, `ci`, `chore`).
