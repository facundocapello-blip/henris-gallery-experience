# ESTADO — HENRIS GALLERY

## Continuidad (bloque de traspaso — se reescribe en cada sesión, ver `docs/PROTOCOLO-IA.md`)
- Actualizado: 2026-12-23 · por: Claude Code
- Carpeta oficial: `C:\Users\fcapello\work\proyectos\henris-gallery-experience`
- Rama de trabajo: `main` · Commit base: `7c8272f` · Preexistentes sin seguimiento: `.codex/hooks.json` y `docs/superpowers/plans/2026-11-07-prueba-cinco-minutos.md` (preservados)
- Publicado: https://facundocapello-blip.github.io/henris-gallery-experience/staging/ · commit desplegado `8a3e04b` · HTTP 200 verificado 2026-12-20 (commit del despliegue según registro previo)
- Estable / rollback: tag `estable-20261130` (`8a3e04b`)
- En curso: nadie. Sin cambios propios pendientes. Sin push ni despliegue.
- Skill `verify` en `.claude/skills/verify/SKILL.md` (servidores en `.claude/launch.json`). Probada el 23/12: unit tests 6/6; app raíz a 1440 y 390 px (pedido de dos obras, dos pagos, saldo $0, sin errores de consola ni desborde); `staging/onboarding-20261031` a 390 px (carga sin errores ni desborde). e2e (tras `npm ci`, con Chromium ya instalado): 19/20; falla previa en `guia-visual.spec.js` escritorio (imagen 310 px, el test pide más de 320), causa: `.phone-capture` limita a 340 px (310 de imagen) desde `b01bf87`; medido igual en `b01bf87`, `5be2d2e` y HEAD; sin corregir.
- HENRIS Creative Studio instalada en `~/.codex/skills/henris-creative-studio` y versionada en `tools/henris-creative-studio`. Validación y dos MP4 sintéticos correctos. Ver PROJECT_STATUS.md.
- Próximo paso de marketing: confirmar el perfil oficial y relevar el estilo antes de fijar el manual. La demo no es catálogo.
- Pendiente histórico de la demo (revalidar antes de actuar): Decidir qué hacer con los 12 PRs abiertos (#1, #6–#17); revisar la rama `rescate/prueba-cinco-minutos-20261130` (a6d70ac: cambio sin commitear de un worktree viejo de OpenCode en `preview/henris-propuesta-gemini-20261106/index.html`, rescatado el 30/11); pendientes de `PROJECT_STATUS.md`.
- Inventario histórico de ramas del 30/11 (ia-estado informó 0 sin integrar el 20/12): `approved/henris-panel-v2-visual-20261015`, `backup/main-before-compact-mapping-20261016`, `backup/main-before-henris-commercial-tour-20261015`, `backup/main-before-henris-howto-20261016`, `backup/main-before-mapping-guide-20261015`, `backup/main-before-qa-pr1-20261015`, `backup/main-before-v2-merge-20261015`, `feat/gallery-approved-experience`, `feat/henris-astra-dos-paneles`, `feat/henris-claude-haiku-original`, `feat/henris-gemini-original`, `feat/henris-mapeo-campos-origen`, `feat/henris-mapeo-compacto`, `feat/henris-mapeo-maqueta-v3-v1`, `feat/henris-mapeo-relaciones-pedido`, `feat/henris-matias-combinada-candidata`, `feat/henris-qwen-review-original`, `feat/henris-v4-gemini-integration`, `feat/henris-v4-iphone-real-appsheet`, `preview-mapeo-excel`, `preview-mapeo-muestra2`, `staging/henris-gemini-fusion-20261020`, `staging/henris-v4-20261019`
- Ramas archivadas el 2026-11-30 (tag `archivo/<rama>`): `feat/henris-guia-mapeo`, `feat/henris-guia-uso-interactiva`, `feat/henris-panel-premium-v2`, `feat/henris-panel-real`, `feat/henris-presentacion-comercial`. Las 12 ramas `feat/*` con PR abierto se conservaron (también tienen tag `archivo/*`).
- Decisiones cerradas (no revertir): Es una demo con datos ficticios: no conectar ni modificar AppSheet producción, STAGING ni Google Sheets sin tarea y permiso explícitos.

Actualizado: 2026-11-12 (candidata narrativa revisada del 9/11; cambios del 12/11 fuera del repo, ver «Abierto»).

## Publicado
- [Presentación narrativa](https://facundocapello-blip.github.io/henris-gallery-experience/staging/henris-narrativa-20261109/): `106b9b1`, HTTP 200, HTML idéntico al repo (SHA-256 `e73520e5…`), cinco escenas y ficha $100/$40/$60 verificadas en navegador, consola sin errores; workflow `42575466605` exitoso. La guía de cuatro pasos y la propuesta del 6/11 siguen respondiendo 200.
- [Propuesta Gemini con prueba de 5 minutos](https://facundocapello-blip.github.io/henris-gallery-experience/staging/henris-propuesta-gemini-20261106/): `6b785b5`, HTTP 200, HTML igual al repo, bloque y botón presentes en navegador, consola sin errores; workflow `42375113646` exitoso. Rollback: `03d8dfc`.
- [Guía visual](https://facundocapello-blip.github.io/henris-gallery-experience/staging/guia-visual-prueba-20261029/): «Henris Gallery · Guía visual», capturas editadas con íconos; `main` en `03d8dfc`. HTTP 200, consola sin errores y HTML idéntico al repo. Workflow `42324890542`: success.
- [Entrada](https://facundocapello-blip.github.io/henris-gallery-experience/staging/): «Henris Gallery · guía de uso», 200 y consola sin errores; enlaza práctica, app, video, chuleta y mapeo. La guía visual tiene URL propia.
- AppSheet `7f05d824` (`HENRIS-982559713`), versión `1.000413`: botones y cuatro títulos traducidos, verificados parcialmente; acceso Google, dos usuarios según registro previo. `Facturado` y `Conciliado_Contabilidad` tienen inicial `NO` según revisión 31/10.
- Demo video `staging/henris-web-20261031/` y demás rutas registradas en `PROJECT_STATUS.md`; video y pasos se verificaron el 02/11. Mail al Duque enviado el 31/10; textos en `docs/PROXIMOS-PASOS.md` y `docs/MAIL-DUQUE.md`.

## Abierto
- Prueba de contenido: 1/1; `npm test`: 4/4. Pendiente revisión móvil y devolución del amigo.
- Pedir a su amigo que pruebe la guía visual y la app; necesita cuenta Google autorizada. Revisar títulos restantes y descripción de cotización sin alterar cálculos.
- Probar Safari/iPhone real y VoiceOver; Playwright local no está instalado. La guía publicada se probó con clics programáticos, no con un iPhone físico.
- Marine sin usuario; datos de prueba de «Casa Vidal» se conservan por decisión de Facundo.
- Histórico parcial aceptado para la prueba: 58 pedidos en la vista; 11 números del Excel no aparecían, causa no investigada. No completar ni borrar por ahora.
- Auditoría 31/10: falta cantidad, vista consolidada de deudores y el onboarding acepta sobrepagos. Revisar antes de uso operativo.
- Comparar la propuesta Gemini con la guía anterior; Playwright local no está instalado.
- Candidata narrativa del 9/11 publicada en `/staging/henris-narrativa-20261109/`: HTML único de 273.658 bytes, cinco momentos y ficha acumulativa $100/$40/$60, enlace a `7f05d824`, sin errores de consola. Queda pendiente la devolución del amigo; Safari/iPhone real y lector de pantalla sin probar.
- `ESTADO.md` y `PROJECT_STATUS.md` se actualizan con cada iteración; el código de la propuesta y de la narrativa está subido.
- 12/11, fuera del repo: AppSheet `7f05d824` con títulos de formulario «Pedido», «Obra» y «Pago», y bloque «Informe de ejemplo» (solo textos, sin cálculos; verificado tras recargar). Presentación «Tu semana con Henris» v8.1 publicada como artifact de Claude. Especificación del resumen semanal de Análisis en el proyecto de Claude, pendiente de confirmar. Dos cambios sin commitear en la PC: sin verificar desde esta sesión.

## Trampas
- Dos apps homónimas: usar `7f05d824`; `3300a579` tiene rota el alta de pedido.
- Pages cachea: contrastar SHA-256; HTTP 200 no garantiza interacción. El video tuvo un IIFE sin invocar y una llave faltante; se corrigió el 02/11.
- AppSheet puede ignorar clics y tipeo simulados: el QA anterior de `Comentarios` fue falso positivo.
- La lista de pedidos, el video y algunas capturas originales muestran datos reales o personales; no publicar sin anonimizar. La guía visual usa capturas editadas y saldo ficticio.
