#!/data/data/com.termux/files/usr/bin/env python

"""
Upload image from clipboard and return Markdown link.

"""

from __future__ import annotations

import argparse
import pickle
import subprocess
from datetime import datetime
from io import BytesIO
from traceback import print_exc
from urllib.parse import urljoin
from typing import TYPE_CHECKING
from collections import namedtuple
from pathlib import Path
from typing import Iterator
from typing import Any


CONFIG_PATH = Path(Path("~").expanduser()).joinpath(".upimg_config.pkl")
CONFIG_FIELDS: list[str] = [
    "service",
    "username",
    "password",
    "upload_path",
    "url_base",
]
CONFIG_DEFAULTS: list[str] = ["", "", "", "/", "https://test.upimg.com"]
ConfigTuple: type = namedtuple("ConfigTuple", CONFIG_FIELDS)


def send_notify(title: str = "UpImg", message: str = "") -> bool:
    """Send a desktop notification through the Linux notify-send utility."""
    try:
        subprocess.run(["notify-send", title, message], check=True, capture_output=True)
        return True
    except (FileNotFoundError, subprocess.CalledProcessError):
        return False


def get_clipboard_file_paths() -> list[str]:
    """Return file paths supplied by the Linux clipboard, if available."""
    try:
        result = subprocess.run(
            ["xclip", "-selection", "clipboard", "-t", "text/uri-list", "-o"],
            capture_output=True,
            text=True,
            check=True,
        )
    except (FileNotFoundError, subprocess.CalledProcessError):
        return []
    paths: list[str] = []
    for line in result.stdout.splitlines():
        if line.startswith("file://"):
            from urllib.parse import unquote, urlparse

            candidate = unquote(urlparse(line).path)
            if candidate and Path(candidate).is_file():
                paths.append(candidate)
    return paths


class ClipboardFile:
    @property
    def file_objects(self):

        from PIL import Image, ImageGrab

        file_paths = get_clipboard_file_paths()
        if file_paths:
            for path in file_paths:
                if Path(path).is_file():
                    fp = open(path, "rb")
                    ext = (str(Path(path).with_suffix("")), Path(path).suffix)[1].lower()
                    yield fp, ext
            return
        image = ImageGrab.grabclipboard()
        if isinstance(image, Image.Image):
            image_bytes_io = BytesIO()
            image.save(image_bytes_io, format="PNG")
            image_bytes_io.seek(0)
            yield image_bytes_io, ".png"


def set_config() -> None:

    args = {}
    print("--- UpImg Configuration Setup ---")
    for field, default in zip(CONFIG_FIELDS, CONFIG_DEFAULTS):
        display_default = f" [{default}]" if default else ""
        value = input(f"{field.replace('_', ' ')}{display_default}: ").strip()
        args[field] = value or default
    with open(CONFIG_PATH, "wb") as fp:
        pickle.dump(ConfigTuple(**args), fp)


def get_config():

    with open(CONFIG_PATH, "rb") as fp:
        return pickle.load(fp)


class UpImage:
    def __init__(self, config: Any) -> None:
        import upyun

        self.upyun = upyun.UpYun(config.service, config.username, config.password)
        self.upload_path = config.upload_path

    def upload(self):

        path_list = []
        clipboard_file = ClipboardFile()
        for file, ext in clipboard_file.file_objects:
            full_path = self.upload_path.rstrip("/") + "/" + datetime.now().strftime("%Y%m%d%H%M%S%f") + ext
            self.upyun.put(full_path, file)
            file.close()
            path_list.append(full_path)
        return path_list


def parse_args():

    parser = argparse.ArgumentParser(description="Upload image from clipboard and return Markdown link.")
    parser.add_argument("-c", "--config", action="store_true", help="file upload config")
    return parser.parse_args()


def main() -> None:

    from pyperclip import copy as copy2clipboard

    args = parse_args()
    if args.config:
        try:
            set_config()
            print('\nConfig success! Run the script from your Linux desktop session.')
        except Exception:
            print_exc()
    else:
        if not Path(CONFIG_PATH).exists():
            message = "Config file is not found. Please setup profile parameters first.\nUsage: upimg --config"
            send_notify(
                "Config Missing",
                "Execute configuration step via terminal instruction profile.",
            )
            print(message)
            return
        config = get_config()
        try:
            send_notify(title="UpImg", message="Uploading file payload...")
            up = UpImage(config)
            markdown_links = [f"![]({urljoin(config.url_base, path)})" for path in up.upload()]
            files_count = len(markdown_links)
            if files_count > 0:
                joined_markdown = "\n".join(markdown_links)
                copy2clipboard(joined_markdown)
                send_notify(
                    title=f"{files_count} Upload Success",
                    message="Link ready to paste via Ctrl+V",
                )
                print(joined_markdown)
            else:
                send_notify(
                    title="Upload Cancelled",
                    message="No valid file object image data parsed from clipboard.",
                )
        except Exception:
            error_log = Path("./upimg-error.log").absolute()
            with open(error_log, "w") as fp:
                print_exc(file=fp)
            send_notify("Execution Error!!!", message=f"Trace log written to: {error_log}")
            print(f"Error detected. Visual diagnostic footprint isolated inside {error_log}")


if __name__ == "__main__":
    raise SystemExit(main())
