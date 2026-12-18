---
name: clima
description: Consulta la temperatura y el clima actual ejecutando un script local contra Open-Meteo, sin buscar en la web. Por defecto usa la ciudad actual del usuario (geolocalización por IP); acepta otra ciudad como argumento. Úsala cuando pidan "fijate en la temperatura", "el clima local" o el clima de una ciudad.
argument-hint: "[ciudad]"
---

# clima

Obtiene el clima actual con un script local (`scripts/clima.py`, solo biblioteca estándar de Python, APIs públicas sin clave). El dato lleva la hora de la medición, así que evita las lecturas sin fecha de la búsqueda web.

## Uso

Ciudad actual (se detecta por la IP pública, ubicación aproximada):

```bash
python3 -I .claude/skills/clima/scripts/clima.py
```

Otra ciudad (nombre en texto libre; se geocodifica con Open-Meteo):

```bash
python3 -I .claude/skills/clima/scripts/clima.py "Ciudad de México"
```

## Instrucciones

1. Si el usuario no indicó ciudad (`/clima` solo, "el clima local", "mi ciudad"), ejecuta el script sin argumentos. Si indicó una ciudad, pásala como argumento. No uses WebSearch para la temperatura actual.
2. Responde en español con los datos que imprime el script en una tabla markdown de dos columnas (Dato | Valor), con estas filas en este orden: Ciudad, Hora de la medición, Temperatura, Sensación térmica, Condición, Humedad, Viento, Precipitación. Antes de la tabla no pongas más que el título de la ciudad si hace falta; después de la tabla añade una nota solo si hay algo que avisar (ciudad de respaldo, ubicación aproximada por IP).
3. Si el script imprime que usó la ciudad de respaldo, o no encuentra la ciudad, dilo tal cual. Si falla (sin red, API caída), no inventes un valor.
4. Si hay un `/loop` activo, usa la misma tabla y no añadas texto extra.

## Privacidad

Sin argumentos, el script consulta `ipwho.is` para estimar la ciudad, lo que expone la IP pública a ese servicio. Con una ciudad como argumento no se hace esa consulta.
