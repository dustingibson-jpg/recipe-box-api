# Security Notes

**Date:** 2026-12-12

## Current open-API exposure

- [2026-12-12] Anonymous `GET /recipes` returned `200 OK` with both public and non-public recipes (exposing `id: 3`, `"Secret family hot sauce"`, `is_public: false`).
- [2026-12-12] Anonymous `PATCH /recipes/3` returned `200 OK` and modified the private recipe's title to `"Totally stolen hot sauce"` without authentication or ownership checks.
- [2026-12-12] Anonymous `DELETE /recipes/4` returned `204 No Content` and permanently deleted a recipe record without verifying caller identity or permissions.
