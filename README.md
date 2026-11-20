# 🎙️ Transcripción de audios segmentados

Descarga vídeos desde URLs de redes sociales, transcribe los segmentos con [OpenAI Whisper](https://github.com/openai/whisper) y funciona sin Google Drive ni Colab.

## 🔄 Flujo

1. `python descargar.py` descarga los vídeos brutos de las URLs de `urls.txt` a `audios_brutos_sin_segmentar/`.
2. Un revisor humano experto en fonética y tecnologías del habla segmenta y limpia esos vídeos directamente, colocando los segmentos resultantes en `audios_limpios_segmentados/`.
3. `python transcribir.py` transcribe los audios de `audios_limpios_segmentados/` y escribe cada resultado en `textos/`.

La segmentación y la limpieza son manuales: no hay etapa intermedia de audio bruto segmentado, y el pipeline no incluye ninguna separación automática de voz ni de ruido.

## 📁 Estructura

```
urls.txt                       # una URL de redes sociales por línea
audios_brutos_sin_segmentar/   # vídeos brutos descargados directamente desde las URLs
audios_limpios_segmentados/    # segmentos segmentados y revisados por un especialista en tecnología del habla
textos/                        # transcripciones de los audios de audios_limpios_segmentados/
descargar.py                   # descarga con yt-dlp
transcribir.py                 # transcripción con Whisper
```

## ⚙️ Instalación

Necesitas Python 3.9+ y [ffmpeg](https://ffmpeg.org/) en el PATH (lo usan yt-dlp y Whisper).

```bash
pip install -r requirements.txt
```

El primer arranque descarga los pesos del modelo de Whisper.

## 🚀 Uso

```bash
python descargar.py
python transcribir.py
```

Opciones de descarga:

```bash
python descargar.py --urls ruta/urls.txt --salida ruta/audios_brutos_sin_segmentar
python descargar.py --formato bestvideo+bestaudio/best --sobrescribir
```

Opciones de transcripción:

```bash
python transcribir.py --modelo large
python transcribir.py --modelo tiny --idioma es
python transcribir.py --sobrescribir
python transcribir.py --audios ruta/segmentos --textos ruta/textos
```

- `descargar.py` omite los vídeos ya descargados; usa `--sobrescribir` para forzarlos.
- `--formato` acepta cualquier selector de formato de yt-dlp; por defecto se descarga el mejor vídeo con audio.
- Por defecto se omiten los audios que ya tienen su `.txt`; usa `--sobrescribir` para forzarlos.
- Carpetas y rutas se resuelven respecto al directorio del script, así que puedes ejecutarlo desde cualquier sitio.

## 🧠 Modelos

| Modelo | VRAM | Uso |
|--------|------|-----|
| `tiny` | ~1 GB | pruebas rápidas |
| `base` | ~1 GB | uso ligero |
| `small` | ~2 GB | equilibrio (por defecto) |
| `medium` | ~5 GB | más precisión |
| `large` | ~10 GB | máxima precisión |
| `turbo` | ~6 GB | rápido y preciso |
