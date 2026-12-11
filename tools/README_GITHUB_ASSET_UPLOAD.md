# GitHub Asset Upload Tool

This repository includes a binary-safe uploader for PNG, JPG, WebP, MP4, WAV, MP3, and ordinary text assets.

## What it does

- Reads local files without converting or recompressing them.
- Creates Git blobs using Base64 encoding.
- Builds one Git tree and one commit for a batch of files.
- Advances the selected branch without force-pushing.
- Verifies each uploaded path through GitHub's Contents API.
- Keeps the GitHub token in the local environment; it is never written into the repository.

## Requirements

- Python 3.9+
- A GitHub fine-grained personal access token with **Contents: Read and write** permission for the target repository.
- Keep each ordinary Git file below 50 MB. For larger media, use Git LFS.

## Example

Place generated assets in a local `exports/` folder, then run:

```bash
export GH_TOKEN="YOUR_GITHUB_TOKEN"
python tools/github_asset_uploader.py \
  --repo dryads22/MOTION-GRAPHICS \
  --branch main \
  --base-dir ./exports \
  --message "Archive approved visual references" \
  --file sleeper_master.png=PROJECTS/KALAH-BERNEGOSIASI-DENGAN-TIDUR/04_VISUAL_BIBLE/CHARACTERS/SLEEPER_01_MASTER_V1.0.png \
  --file bedroom_master.png=PROJECTS/KALAH-BERNEGOSIASI-DENGAN-TIDUR/04_VISUAL_BIBLE/ENVIRONMENTS/ENV_BEDROOM_01_MASTER_V1.0.png \
  --file props.png=PROJECTS/KALAH-BERNEGOSIASI-DENGAN-TIDUR/04_VISUAL_BIBLE/PROPS/ENV_BEDROOM_01_PROP_REFERENCE_V1.0.png
```

On Windows PowerShell, set the token for the current session with:

```powershell
$env:GH_TOKEN = "YOUR_GITHUB_TOKEN"
```

Then run the same Python command (use backticks for PowerShell line continuation, or put it on one line).

## Assistant-assisted upload workflow

When an asset is attached in a ChatGPT conversation and its bytes are available to the assistant, the GitHub Git Data API integration can upload it without the local script by:
1. Reading the exact attachment bytes.
2. Creating a Git blob with Base64 encoding.
3. Creating a tree entry with mode `100644`.
4. Creating a commit and advancing the branch safely.
5. Fetching the resulting repository path to verify the binary.

This is a separate upload route from the text-only Contents wrapper. It must be verified for each upload; never claim success before the final read-back.

## Recommended project paths

- Character master: `PROJECTS/KALAH-BERNEGOSIASI-DENGAN-TIDUR/04_VISUAL_BIBLE/CHARACTERS/`
- Environment master: `PROJECTS/KALAH-BERNEGOSIASI-DENGAN-TIDUR/04_VISUAL_BIBLE/ENVIRONMENTS/`
- Prop references: `PROJECTS/KALAH-BERNEGOSIASI-DENGAN-TIDUR/04_VISUAL_BIBLE/PROPS/`
- Episode keyframes: `PROJECTS/KALAH-BERNEGOSIASI-DENGAN-TIDUR/EPISODES/<EPISODE_FOLDER>/KEYFRAMES/`
- Episode video/audio exports: `PROJECTS/KALAH-BERNEGOSIASI-DENGAN-TIDUR/EPISODES/<EPISODE_FOLDER>/MEDIA/`

Do not upload secrets, API keys, private credentials, or unrelated personal files.
