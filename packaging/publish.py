#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
packaging/publish.py — Plugin Downloader-ის შეფუთვა და `qgis-plugins-repo`-ში
გამოქვეყნება.

    python packaging/publish.py <dist_repo_path>

აკეთებს:
  1. source ფოლდერს `<dist>/plugin_downloader/` (module-ების სარკე);
  2. `<dist>/plugins/plugin_downloader.zip`-ს (top-folder plugin_downloader/);
  3. `<dist>/plugins.xml`-ში <pyqgis_plugin> ჩანაწერს — ვერსია და ველები
     source-ის metadata.txt-იდან (არსებული ჩანაწერი ცვლდება, თუ არაა — ემატება).

stdout-ში ბეჭდავს მხოლოდ ვერსიას (workflow-სთვის); ლოგები stderr-ში.
"""

import configparser
import html
import os
import re
import shutil
import sys
import zipfile

PKG = "plugin_downloader"
MODULES = ["__init__.py", "plugin.py", "gui.py", "core.py", "qt.py",
           "i18n.py", "standalone.py"]
EXTRA = ["metadata.txt", "icon.svg"]
DOWNLOAD_BASE = "https://plugins.qgis.ge/plugins/"

ENTRY_TEMPLATE = (
    '  <pyqgis_plugin name="{name}" version="{version}">\n'
    '    <description>{description}</description>\n'
    '    <about>{about}</about>\n'
    '    <version>{version}</version>\n'
    '    <qgis_minimum_version>{qmin}</qgis_minimum_version>\n'
    '    <qgis_maximum_version>{qmax}</qgis_maximum_version>\n'
    '    <homepage>{homepage}</homepage>\n'
    '    <file_name>{file_name}</file_name>\n'
    '    <download_url>{download}</download_url>\n'
    '    <author_name>{author}</author_name>\n'
    '    <email>{email}</email>\n'
    '    <tracker>{tracker}</tracker>\n'
    '    <repository>{repository}</repository>\n'
    '    <tags>{tags}</tags>\n'
    '    <experimental>{experimental}</experimental>\n'
    '    <deprecated>{deprecated}</deprecated>\n'
    '  </pyqgis_plugin>\n'
)


def log(*a):
    print(*a, file=sys.stderr)


def main():
    if len(sys.argv) < 2:
        log("usage: publish.py <dist_repo_path>")
        sys.exit(2)
    dist = sys.argv[1]
    src = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    cfg = configparser.ConfigParser(interpolation=None)
    cfg.read(os.path.join(src, "metadata.txt"), encoding="utf-8")
    g = cfg["general"]
    version = g.get("version", "0.0.0").strip()

    # 1. source ფოლდერის სარკე
    ddir = os.path.join(dist, PKG)
    os.makedirs(ddir, exist_ok=True)
    for fn in MODULES + EXTRA:
        shutil.copyfile(os.path.join(src, fn), os.path.join(ddir, fn))
    log("mirrored source ->", ddir)

    # 2. ZIP — დეტერმინისტული (ფიქსირებული თარიღი), რომ იდენტური შიგთავსი
    #    იდენტურ ბაიტებს იძლეოდეს და ზედმეტი commit არ ხდებოდეს.
    os.makedirs(os.path.join(dist, "plugins"), exist_ok=True)
    zpath = os.path.join(dist, "plugins", PKG + ".zip")
    fixed_date = (1980, 1, 1, 0, 0, 0)
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
        for fn in MODULES + EXTRA:
            data = open(os.path.join(src, fn), "rb").read()
            info = zipfile.ZipInfo(PKG + "/" + fn, date_time=fixed_date)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            z.writestr(info, data)
    log("built zip ->", zpath)

    # 3. plugins.xml
    def esc(s):
        return html.escape((s or "").strip(), quote=False)

    entry = ENTRY_TEMPLATE.format(
        name=esc(g.get("name", PKG)),
        version=esc(version),
        description=esc(g.get("description", "")),
        about=esc(g.get("about", "")),
        qmin=esc(g.get("qgisminimumversion", "3.0")),
        qmax=esc(g.get("qgismaximumversion", "4.99")),
        homepage=esc(g.get("homepage", "")),
        author=esc(g.get("author", "")),
        email=esc(g.get("email", "")),
        tracker=esc(g.get("tracker", "")),
        repository=esc(g.get("repository", "")),
        tags=esc(g.get("tags", "")),
        experimental=esc(g.get("experimental", "False")),
        deprecated=esc(g.get("deprecated", "False")),
        download=DOWNLOAD_BASE + PKG + ".zip",
        file_name=PKG + ".zip",
    )

    xmlpath = os.path.join(dist, "plugins.xml")
    xml = open(xmlpath, encoding="utf-8").read()
    block_re = re.compile(r'[ \t]*<pyqgis_plugin\b.*?</pyqgis_plugin>\n', re.S)

    def is_ours(m):
        return (PKG + ".zip") in m.group(0)

    if any(is_ours(m) for m in block_re.finditer(xml)):
        xml = block_re.sub(lambda m: entry if is_ours(m) else m.group(0), xml)
        log("replaced existing plugins.xml entry")
    else:
        xml = xml.replace("</plugins>", entry + "</plugins>")
        log("inserted new plugins.xml entry")
    open(xmlpath, "w", encoding="utf-8", newline="\n").write(xml)

    print(version)  # stdout: მხოლოდ ვერსია


if __name__ == "__main__":
    main()
