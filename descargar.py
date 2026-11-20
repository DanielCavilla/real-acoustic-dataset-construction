"""Descarga con yt-dlp los vídeos brutos de las URLs de redes sociales de urls.txt."""

import argparse
from pathlib import Path

BASE = Path(__file__).resolve().parent


def leer_urls(archivo: Path) -> list[str]:
    if not archivo.is_file():
        raise SystemExit(f"No se encontró el archivo de URLs: {archivo}")
    return [
        linea.strip()
        for linea in archivo.read_text(encoding="utf-8").splitlines()
        if linea.strip() and not linea.lstrip().startswith("#")
    ]


def descargar(args: argparse.Namespace) -> None:
    try:
        import yt_dlp
    except ImportError as error:
        raise SystemExit("Instala las dependencias con: pip install -r requirements.txt") from error

    carpeta = Path(args.salida)
    carpeta.mkdir(parents=True, exist_ok=True)

    urls = leer_urls(Path(args.urls))
    if not urls:
        raise SystemExit(f"No hay URLs en {args.urls}")

    opciones = {
        "format": args.formato,
        "outtmpl": str(carpeta / "%(id)s.%(ext)s"),
        "noplaylist": True,
        "overwrites": args.sobrescribir,
    }

    print(f"Descargas: {len(urls)} | Destino: {carpeta} | Formato: {args.formato}")
    errores = (yt_dlp.DownloadError, OSError)

    with yt_dlp.YoutubeDL(opciones) as ydl:
        for url in urls:
            try:
                info = ydl.extract_info(url, download=False)
                id_video = info.get("id", "")
                existentes = list(carpeta.glob(f"{id_video}.*")) if id_video else []
                if existentes and not args.sobrescribir:
                    print(f"Ya descargado: {url} -> {existentes[0].name}")
                    continue
                ydl.process_info(info)
                print(f"OK: {url}")
            except errores as error:
                print(f"ERROR: {url}: {error}")

    print("Listo")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--urls", default=str(BASE / "urls.txt"), help="Archivo con una URL de redes sociales por línea")
    parser.add_argument(
        "--salida",
        default=str(BASE / "audios_brutos_sin_segmentar"),
        help="Carpeta de los vídeos descargados",
    )
    parser.add_argument(
        "--formato",
        default="bestvideo+bestaudio/best",
        help="Selector de formato de yt-dlp",
    )
    parser.add_argument("--sobrescribir", action="store_true", help="Volver a descargar vídeos ya existentes")
    descargar(parser.parse_args())


if __name__ == "__main__":
    main()
