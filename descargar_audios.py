"""Descarga con yt-dlp el audio de las URLs de entrada_descarga.csv en WAV a 44,1 kHz."""

import argparse
import csv
from pathlib import Path

BASE = Path(__file__).resolve().parent
MUESTREO = 44100


def leer_entradas(archivo: Path) -> list[dict[str, str]]:
    if not archivo.is_file():
        raise SystemExit(f"No se encontró el archivo de entrada: {archivo}")
    
    entradas = []
    with open(archivo, mode="r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames or "nombre_audio" not in reader.fieldnames or "enlace" not in reader.fieldnames:
            raise SystemExit(f"El archivo CSV {archivo} debe contener las columnas 'nombre_audio' y 'enlace'.")
        for row in reader:
            nombre = row.get("nombre_audio", "").strip()
            enlace = row.get("enlace", "").strip()
            if nombre and enlace:
                entradas.append({"nombre_audio": nombre, "enlace": enlace})
    return entradas


def descargar(args: argparse.Namespace) -> None:
    try:
        import yt_dlp
    except ImportError as error:
        raise SystemExit("Instala las dependencias con: pip install -r requirements.txt") from error

    carpeta = Path(args.salida)
    carpeta.mkdir(parents=True, exist_ok=True)

    entradas = leer_entradas(Path(args.entrada))
    if not entradas:
        raise SystemExit(f"No hay entradas válidas en {args.entrada}")

    opciones = {
        "format": args.formato,
        "noplaylist": True,
        "overwrites": args.sobrescribir,
        "postprocessors": [{"key": "FFmpegExtractAudio", "preferredcodec": "wav"}],
        "postprocessor_args": {"default": ["-ar", str(MUESTREO)]},
    }

    print(f"Descargas: {len(entradas)} | Destino: {carpeta} | Salida: WAV {MUESTREO} Hz")
    errores = (yt_dlp.DownloadError, OSError)

    with yt_dlp.YoutubeDL(opciones) as ydl:
        for item in entradas:
            nombre_audio = item["nombre_audio"]
            url = item["enlace"]
            destino = carpeta / f"{nombre_audio}.wav"

            if destino.exists() and not args.sobrescribir:
                print(f"Ya descargado: {nombre_audio} -> {destino.name}")
                continue

            ydl.params["outtmpl"] = str(carpeta / f"{nombre_audio}.%(ext)s")
            try:
                ydl.download([url])
                print(f"OK: {nombre_audio} -> {url}" + (f" -> {destino.name}" if destino.exists() else ""))
            except errores as error:
                print(f"ERROR: {url} ({nombre_audio}): {error}")

    print("Listo")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--entrada",
        default=str(BASE / "entrada_descarga.csv"),
        help="Archivo CSV con las columnas nombre_audio y enlace",
    )
    parser.add_argument(
        "--salida",
        default=str(BASE / "audios_brutos_sin_segmentar"),
        help="Carpeta de los audios descargados",
    )
    parser.add_argument(
        "--formato",
        default="bestaudio/best",
        help="Selector de formato de yt-dlp para el audio de origen",
    )
    parser.add_argument("--sobrescribir", action="store_true", help="Volver a descargar audios ya existentes")
    descargar(parser.parse_args())


if __name__ == "__main__":
    main()
