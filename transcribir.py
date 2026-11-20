"""Transcribe los audios de la carpeta local usando OpenAI Whisper."""

import argparse
from pathlib import Path

BASE = Path(__file__).resolve().parent
EXTENSIONES = {".wav", ".mp3", ".m4a", ".flac", ".ogg", ".opus", ".aac"}


def buscar_audios(carpeta: Path) -> list[Path]:
    return sorted(
        archivo
        for archivo in carpeta.iterdir()
        if archivo.is_file() and archivo.suffix.lower() in EXTENSIONES
    )


def transcribir(args: argparse.Namespace) -> None:
    import whisper

    carpeta_audios = Path(args.audios)
    carpeta_textos = Path(args.textos)

    for carpeta in (carpeta_audios, carpeta_textos):
        carpeta.mkdir(parents=True, exist_ok=True)

    audios = buscar_audios(carpeta_audios)
    if not audios:
        raise SystemExit(f"No hay audios en {carpeta_audios}")

    print(f"Modelo: {args.modelo} | Idioma: {args.idioma} | Audios: {len(audios)}")
    model = whisper.load_model(args.modelo)

    for audio in audios:
        destino = carpeta_textos / f"{audio.stem}.txt"
        if destino.exists() and not args.sobrescribir:
            print(f"Ya transcrito: {audio.name}")
            continue

        try:
            resultado = model.transcribe(str(audio), language=args.idioma, verbose=False)
            texto = resultado["text"].strip()
            destino.write_text(texto, encoding="utf-8")
            print(f"OK: {audio.name} -> {destino}")
        except OSError as error:
            print(f"ERROR: {audio.name}: {error}")

    print("Listo")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--audios",
        default=str(BASE / "audios_limpios_segmentados"),
        help="Carpeta con los segmentos revisados",
    )
    parser.add_argument("--textos", default=str(BASE / "textos"), help="Carpeta de salida de los .txt")
    parser.add_argument("--modelo", default="small", help="Modelo de Whisper: tiny, base, small, medium, large, turbo")
    parser.add_argument("--idioma", default="es", help="Idioma del audio")
    parser.add_argument("--sobrescribir", action="store_true", help="Volver a transcribir archivos ya existentes")
    transcribir(parser.parse_args())


if __name__ == "__main__":
    main()
