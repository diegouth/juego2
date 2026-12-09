# 📦 Publicar la Release `v1.0.0` en GitHub

El repositorio ya tiene el commit, el tag y los artefactos. Faltan dos pasos
manuales (o vía API) para que la página de *Releases* tenga los adjuntos.

## 1. Subir rama, main y tag

```bash
git push origin feature/actividad-3-liberacion
git push origin main
git push origin v1.0.0
```

## 2. Crear la Release en la interfaz

1. Abre <https://github.com/diegouth/juego2/releases/new>.
2. Selecciona el tag **v1.0.0**.
3. Título: `v1.0.0 — La Llave del Laberinto`.
4. Descripción: pega el contenido de
   [`docs/NOTAS-v1.0.0.md`](NOTAS-v1.0.0.md).
5. Adjunta:
   - `build/llave-del-laberinto-v1.0.0.apk`
   - `build/llave-del-laberinto-v1.0.0-web.zip`
6. Marca **Set as the latest release** y publica.

## 3. Alternativa con GitHub CLI

```bash
gh release create v1.0.0 \
  build/llave-del-laberinto-v1.0.0.apk \
  build/llave-del-laberinto-v1.0.0-web.zip \
  --title "v1.0.0 — La Llave del Laberinto" \
  --notes-file docs/NOTAS-v1.0.0.md
```

## 4. Verificación

```bash
# El tag debe apuntar al commit de release
git ls-remote --tags origin | grep v1.0.0

# Los enlaces del README deben responder
curl -sI https://github.com/diegouth/juego2/releases/download/v1.0.0/llave-del-laberinto-v1.0.0.apk
```

> Si el push pide credenciales, usa un token con permiso `repo` o configura
> `gh auth login`. Los binarios son grandes: no los agregues a Git; súbelos
> como adjuntos de la Release.
