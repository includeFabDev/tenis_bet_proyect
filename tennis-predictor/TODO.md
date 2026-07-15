## Plan de implementación (arquitectura inicial)

- [ ] Crear estructura base backend/etl + FastAPI skeleton (ya creado en esta iteración)
- [ ] Agregar configuración (.env.example) y lectura de variables
- [ ] Agregar conexión PostgreSQL + migraciones (Alembic)
- [ ] Implementar esquema SQL de PostgreSQL (players/tournaments/matches/rankings/elo_ratings)
- [ ] Implementar ETL real (CSV -> tablas) con validaciones
- [ ] Implementar pipeline de Elo (global + superficie)
- [ ] Conectar endpoints `/player/{name}` y `/predict` a la BD
- [ ] Agregar tests (pytest) y CI (GitHub Actions)
- [ ] Preparar Flutter app (consumo de API)

