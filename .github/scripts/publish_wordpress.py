"""Publish a built ZIP to WordPress.org without changing previous releases."""

import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

SLUG = "coolbird-vietnam-address"
REPOSITORY = f"https://plugins.svn.wordpress.org/{SLUG}"
VERSION = r"(?:0|[1-9][0-9]*)(?:\.(?:0|[1-9][0-9]*)){2}"


def svn(*args, password=None):
    result = subprocess.run(
        ["svn", "--non-interactive", "--no-auth-cache", *args],
        input=password, text=True, stdout=subprocess.PIPE, check=True,
    )
    return result.stdout.strip()


def stable_tag(folder):
    readme = (folder / "readme.txt").read_text(encoding="utf-8")
    match = re.search(rf"^Stable tag: ({VERSION})$", readme, re.MULTILINE)
    if not match:
        sys.exit("Missing or invalid Stable tag in readme.txt")
    return match[1]


def contents(folder):
    # A previous release may have been built with a Windows checkout.
    files = {}
    for path in folder.rglob("*"):
        if path.is_file():
            data = path.read_bytes()
            if path.suffix in {".php", ".txt", ".css", ".js", ".po", ".pot", ".json"}:
                data = data.replace(b"\r\n", b"\n")
            files[path.relative_to(folder)] = data
    return files


def publish(version, archive, repository=REPOSITORY):
    password = os.environ.pop("SVN_PASSWORD", "")
    if not re.fullmatch(VERSION, version):
        sys.exit("Invalid release version")
    with TemporaryDirectory() as directory:
        root = Path(directory)
        with ZipFile(archive) as package:
            for entry in package.namelist():
                parts = Path(entry).parts
                if not parts or parts[0] != SLUG or {".svn", ".."} & set(parts):
                    sys.exit("Unexpected ZIP layout")
            package.extractall(root)

        plugin = root / SLUG
        header = (plugin / f"{SLUG}.php").read_text(encoding="utf-8").splitlines()
        if f" * Version: {version}" not in header or stable_tag(plugin) != version:
            sys.exit("Plugin header and Stable tag must match the Git tag")
        for asset in ("assets/css/admin-options.css", "assets/dist/checkout.js",
                      "assets/dist/admin-order.js", "assets/dist/admin-shipping.js"):
            if not (plugin / asset).stat().st_size:
                sys.exit(f"Empty asset: {asset}")

        # Fetch only trunk and the list of tags, never the entire release history.
        wc = root / "svn"
        svn("checkout", "--depth", "immediates", repository, wc)
        svn("update", "--set-depth", "infinity", wc / "trunk")
        trunk = wc / "trunk"
        tag = wc / "tags" / version
        current = stable_tag(trunk)
        if version + "/" in svn("list", repository + "/tags").splitlines():
            svn("export", f"{repository}/tags/{version}", root / "existing")
            if contents(root / "existing") != contents(plugin):
                sys.exit(f"SVN tag {version} has different contents. Use a new version.")
            print(f"WordPress.org already has the same {version} package. No changes.")
            if not password:
                print("::warning::Set SVN_PASSWORD before the next WordPress.org release.")
            return
        if tuple(map(int, version.split("."))) <= tuple(map(int, current.split("."))):
            sys.exit(f"Refusing to replace stable version {current} with {version}")
        if not password:
            sys.exit("Set the SVN_PASSWORD repository secret for the coolbird SVN account")

        # Keep trunk-only source and docs. Remove obsolete runtime files, including old Vite chunks.
        for folder in ("assets", "cities", "i18n", "includes", "languages"):
            for path in (trunk / folder).rglob("*"):
                if path.is_file() and not (plugin / path.relative_to(trunk)).exists():
                    svn("delete", path)
        shutil.copytree(plugin, trunk, dirs_exist_ok=True)
        shutil.copytree(plugin, tag)
        svn("add", "--force", "--no-ignore", trunk, tag)
        print(svn("commit", trunk, tag, "-m", f"Release {version}",
                  "--username", "coolbird", "--password-from-stdin", password=password + "\n"))


if __name__ == "__main__":
    release = sys.argv[1]
    publish(release, Path("dist") / f"{SLUG}-{release}.zip")
