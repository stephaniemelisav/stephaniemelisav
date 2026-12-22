# Cómo se arma este perfil

Todo lo animado son SVG escritos por código: sin JavaScript, sin imágenes externas y con las letras convertidas en trazos.

| Archivo | Qué dibuja |
|---|---|
| `cabecera.py` | El piano roll. Ejecuta mi script de FL Studio y dibuja sus notas |
| `equipo.py` | La escena del equipo y la terminal |
| `personajes.py` | Los personajes, píxel por píxel |
| `tarjetas.py` | Las tarjetas de proyectos |
| `comun.py` | Colores, tipografías y armado del SVG |

```bash
pip install fonttools==4.67.0 brotli uharfbuzz
python generador/cabecera.py
python generador/equipo.py
python generador/tarjetas.py
```

`.github/workflows/cabecera.yml` corre `cabecera.py` todos los días. Las tipografías son Bricolage Grotesque y DM Mono (licencia OFL).
