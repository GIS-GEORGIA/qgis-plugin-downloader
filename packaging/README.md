# Automated publishing

`main`-ში push-ის შემდეგ GitHub Action ([`.github/workflows/publish-to-repo.yml`](../.github/workflows/publish-to-repo.yml))
ავტომატურად:

1. აშენებს `plugin_downloader.zip`-ს ([`packaging/publish.py`](publish.py)),
2. ანახლებს `plugins.xml`-ს ვერსიით `metadata.txt`-იდან,
3. უბიძგებს `GIS-GEORGIA/qgis-plugins-repo`-ში → იქაური Pages ხელახლა ქვეყნდება.

ZIP დეტერმინისტულია (ფიქსირებული თარიღი), ამიტომ უცვლელი შიგთავსი ზედმეტ commit-ს
არ იწვევს.

## ერთჯერადი დაყენება — `PUBLISH_PAT` secret

ორგანიზაცია თიშავs deploy key-ებსა და workflow-ის write-ტოკენს, ამიტომ cross-repo
push-ს სჭირდება **fine-grained Personal Access Token**:

1. GitHub → **Settings → Developer settings → Personal access tokens →
   Fine-grained tokens → Generate new token**.
2. **Resource owner:** `GIS-GEORGIA`. **Repository access:** Only select
   repositories → `qgis-plugins-repo`.
3. **Permissions → Repository → Contents: Read and write**. Generate.
4. დაამატე ტოკენი secret-ად source რეპოში:

   ```bash
   gh secret set PUBLISH_PAT --repo GIS-GEORGIA/qgis-plugin-downloader
   ```
   (ან GitHub UI: Settings → Secrets and variables → Actions → New repository secret,
   სახელი `PUBLISH_PAT`.)

secret-ის დაყენებამდე workflow უსაფრთხოდ გამოტოვებს გამოქვეყნებას (skip, არა შეცდომა).

## ვერსიის აწევა

აწიე `version=` [`metadata.txt`](../metadata.txt)-ში და push — ცვლილება ავტომატურად
გავა რეპოში და საიტზე.

## ხელით გაშვება

Actions → **Publish to qgis-plugins-repo** → **Run workflow**.
