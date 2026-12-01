# Unity AssetBundle Sprite Extractor for Kiếm Thế

This is an **additive, isolated utility** in the existing Blender POC repo. Existing Blender scripts are untouched.

It reads actual Unity AssetBundle `.unity3d` Sprite records with UnityPy, exporting
separate transparent PNG files, names and pivot values in `manifest.json`, and an
optional preview contact sheet of individual sprite components. It does **not**
create or modify assets, compose full characters, or generate replacement GIFs.

## GitHub Actions (no game secrets or files)

Run **Actions → Build Asset Extractor → Run workflow**. CI builds:
- `asset-extractor-docker-amd64`: a gzipped Docker image archive.
- `asset-extractor-offline-py313-linux-x86_64`: Python 3.13, Linux x86_64
  wheels + extractor + offline installation script + checksums.

GitHub may package each downloaded artifact inside an additional ZIP.

**Important:** ChatGPT's Linux workspace has no Docker daemon. A Docker image
cannot directly run here, so use the **offline** bundle. GitHub Actions does not
install anything into the chat automatically. Download the offline tarball,
attach it to the ChatGPT room, then extract and install in the room's workspace.

### ChatGPT Linux workspace (Python 3.13)

```bash
mkdir -p /mnt/data/kt-extractor
tar -xzf asset-extractor-offline-py313-linux-x86_64.tar.gz -C /mnt/data/kt-extractor
bash /mnt/data/kt-extractor/install-offline.sh
/mnt/data/kt-extractor/.venv/bin/python /mnt/data/kt-extractor/extract.py \
  --input /mnt/data/MeleeWCut_2.unity3d \
  --output /mnt/data/armor00-extracted --preview
```

The `.unity3d` asset is a **separate input**: the build never includes
private resources. The user must provide the bundle to this workspace.

### Docker host (e.g. workstation F)

```bash
gunzip -c asset-extractor-docker-linux-amd64.tar.gz | docker load
docker run --rm -v "$PWD:/work" kiemthe-asset-extractor:local \
  --input /work/MeleeWCut_2.unity3d --output /work/output --preview
```

### Checks and limits

- CI checks Python imports including Crunch/ETC-related dependencies, unit
  tests, Docker startup and an offline wheel installation.
- CI does **not** assert real asset decode unless given a real bundle.
  After a CI success, verify at least one authentic `armor00` file in ChatGPT.
- Input files never change; failures write a failed manifest and exit nonzero.
- Output names preserve sprite identifiers (e.g. `BODY_0032.png`).
  Preview files are *individual source parts*, not complete animation frames.
- The offline wheelhouse is pinned to Linux x86_64 + CPython 3.13; it is not
  a cross-platform portable Python runtime.
