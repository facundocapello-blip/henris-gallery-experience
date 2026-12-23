---
name: verify
description: Use when a change in Henris Gallery is about to be called done, committed or published - runs the tests and checks the changed page in a real browser, desktop and 390 px.
---

# Verificar Henris Gallery

Objetivo: no decir «listo» sin haber visto funcionar la página que cambió.

## 1. Pruebas rápidas (siempre)

```sh
node --test tests/domain.test.js tests/narrativa-20261109.test.js tests/prueba-cinco-minutos.test.js
node --check <cada .js que tocaste>
git diff --check
```

## 2. Pruebas de navegador

```sh
npm run test:e2e
```

Necesita `node_modules` (`npm ci`, una sola vez).

En Windows, si falla con `Executable doesn't exist`, no descargar nada: usar un navegador ya instalado.

```powershell
$env:PLAYWRIGHT_CHROMIUM_EXECUTABLE="C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"; npm run test:e2e
```

Falla conocida al 23/12 (anterior a esta skill): `guia-visual.spec.js`, «la captura del pedido aprovecha el espacio», solo en escritorio (310 px contra un mínimo de 320). Cualquier otra falla es nueva.

## 3. Mirar la página que cambió

| Qué se tocó | Servidor (`.claude/launch.json`) | URL local |
| --- | --- | --- |
| `index.html`, `app.js`, `domain.js`, `styles.css` | `henris-app` | `http://127.0.0.1:4173/` |
| Cualquier cosa en `staging/` o `preview/` | `henris-estaticos` | `http://127.0.0.1:4174/<ruta>/index.html` |

`henris-app` solo sirve la app de la raíz: lo demás da 404. En Claude Code usar `preview_start` con esos nombres; en otra herramienta, el mismo comando a mano.

En el navegador, a 1440×1000 y a 390×844:

1. Carga sin errores de consola ni recursos en 404.
2. Sin desplazamiento horizontal: `document.documentElement.scrollWidth <= innerWidth`.
3. Recorrer con clics lo que cambió, no solo mirar la primera pantalla.
4. Si toca la app de la raíz: crear un pedido con dos obras, pagar una parte y después el saldo; el saldo termina en $0 / Pagado.

## 4. Límites (no romper)

- Solo datos ficticios. **No abrir ni usar los enlaces a AppSheet** (`appsheet.com`): es la app real y puede guardar datos.
- Algunas capturas y videos de `staging/` muestran datos reales: no subirlos ni compartirlos.
- No hacer push ni publicar sin OK de Facundo: push a `main` publica.

## 5. Solo después de publicar (con OK)

Workflow de GitHub en verde, URL pública con HTTP 200, HTML igual al del repo (comparar SHA-256) y consola sin errores.

## Informe

Decir qué se corrió con su resultado real, qué página y tamaños se miraron, y qué **no** se probó (Safari/iPhone real y VoiceOver siguen pendientes).
