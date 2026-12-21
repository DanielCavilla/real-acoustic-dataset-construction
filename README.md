# 🎙️ Descarga y transcripción de audios segmentados

Descarga el audio desde URLs de redes sociales en WAV a 44,1 kHz y transcribe los segmentos con [OpenAI Whisper](https://github.com/openai/whisper).

![GitHub commit activity](https://img.shields.io/github/commit-activity/t/DanielCavilla/real-acoustic-dataset-construction)

## 🔄 Flujo

```mermaid
flowchart TD
    A["Nombres de audio (opcional) y enlaces de redes sociales<br/>(entrada_descarga.csv)"] --> B["Descarga de audios completos brutos<br/>(descargar_audios.py)<br/>"]
    B --> C["Segmentación y limpieza manual de audio (opcional)"]
    C --> D["Transcripción de segmentos de audio limpios<br/>(transcribir_audios.py)<br/>"]
    B -.->|audios_brutos_sin_segmentar/| C
    C -.->|audios_limpios_segmentados/| D
    D -.->|textos/| E["Transcripciones en formato TXT"]
```

1. `python descargar_audios.py` descarga el audio a partir de las filas de `entrada_descarga.csv` (usando la columna `enlace` para las URLs y la columna `nombre_audio` para nombrar los archivos) a `audios_brutos_sin_segmentar/` en WAV a 44,1 kHz.
2. Un revisor humano especialista en tecnología del habla segmenta y limpia esos audios directamente, colocando los segmentos coherentes resultantes en `audios_limpios_segmentados/`.
3. `python transcribir_audios.py` transcribe los audios de `audios_limpios_segmentados/` y guarda cada resultado en `textos/`.

En este flujo, la segmentación y la limpieza de audio se realizan de forma manual para garantizar la precisión lingüística que exigen ciertos proyectos. Por ejemplo, al utilizar un pódcast de entrevistas para el fine-tuning de un modelo de TTS orientado a generar habla dialectal, no interesa extraer segmentos distribuidos uniformemente a lo largo de toda la pista, sino aislar únicamente las intervenciones del locutor que representa el dialecto objetivo. Por ello, este pipeline prescinde de una etapa intermedia de audio bruto segmentado y no incluye procesos automáticos de separación de voz o reducción de ruido.

## 📁 Estructura

```
entrada_descarga.csv           # archivo CSV con las columnas nombre_audio y enlace
audios_brutos_sin_segmentar/   # audios WAV a 44,1 kHz descargados con los nombres especificados en el CSV
audios_limpios_segmentados/    # audios segmentados y revisados por un especialista en tecnología del habla
textos/                        # transcripciones de los audios de audios_limpios_segmentados/
descargar_audios.py            # descarga con yt-dlp y conversión a WAV 44,1 kHz con ffmpeg usando entrada_descarga.csv
transcribir_audios.py          # transcripción de los segmentos de audio limpios con Whisper
```

## ⚙️ Instalación

Necesitas Python 3.9+ y [ffmpeg](https://ffmpeg.org/) en el PATH (yt-dlp lo usa para convertir a WAV y Whisper para leer los audios).

```bash
pip install -r requirements.txt
```

El primer arranque descarga los pesos del modelo de Whisper.

## 🚀 Uso

```bash
python descargar_audios.py
python transcribir_audios.py
```

Opciones de descarga:

```bash
python descargar_audios.py --entrada ruta/entrada_descarga.csv --salida ruta/audios_brutos_sin_segmentar
python descargar_audios.py --formato bestaudio/best --sobrescribir
```

Opciones de transcripción:

```bash
python transcribir_audios.py --modelo large
python transcribir_audios.py --modelo tiny --idioma es
python transcribir_audios.py --sobrescribir
python transcribir_audios.py --audios ruta/segmentos --textos ruta/textos
```

- `descargar_audios.py` omite los audios `.wav` ya descargados; usa `--sobrescribir` para forzarlos.
- La salida siempre es WAV PCM a 44,1 kHz: `--formato` elige únicamente la pista de audio de origen (por defecto, la mejor disponible).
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
