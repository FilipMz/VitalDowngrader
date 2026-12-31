# Vital Preset Downgrader

Presets saved in a newer version of the [Vital](https://vital.audio) synth will not open in an older version of Vital. This script fixes that. It makes downgraded copies of presets, making them runnable in older Vital versions.

- **Original presets are never changed.** The script writes copies to a separate folder that you choose.
- Presets that already work with your version are copied over unchanged, so everything ends up in one folder.
- It only handles single preset files (`.vital`). It does not handle preset banks (`.vitalbank`).

> **Note:** The script only changes the version number written inside the preset. If a preset uses a feature that your older Vital doesn't have, it may end up sounding different or not working.

---

## What you need

- A Mac or Windows computer
- **Python 3.8 or newer.** This is a free program that runs the script. If you don't have it yet, the steps below show you how to get it.

---

## Step 1: Download the script

1. At the top of this page, click the green **Code** button.
2. Click **Download ZIP**.
3. Find the downloaded ZIP file and unzip it.
4. Move the unzipped folder somewhere easy to find, for example your **Documents** folder.

Inside the folder you will find **`vital_downgrade.py`**. That is the script.

---

## Step 2: Install Python

### Mac

1. Open the **Terminal** app. Press `Cmd + Space`, type **Terminal**, and press `Enter`.
2. Type the following and press `Enter`:

   ```
   python3 --version
   ```

3. - If you see something like `Python 3.12.1`, you already have Python. Go to Step 3.
   - If a window asks you to install the **command line developer tools**, click **Install** and wait for it to finish. That installs Python too.
   - Otherwise, download Python from [python.org/downloads](https://www.python.org/downloads/) and install it like any other app.

### Windows

1. Download Python from [python.org/downloads](https://www.python.org/downloads/).
2. Run the installer. **On the first screen, tick the box "Add python.exe to PATH"** before clicking **Install Now**. Without it, Windows won't find Python.
3. When it's finished, close the installer.

---

## Step 3: Run the script

### Open a terminal in the script's folder

**Mac:**

1. Open **Terminal** (`Cmd + Space`, type **Terminal**, press `Enter`).
2. Type `cd` followed by a space. Don't press `Enter` yet.
3. Drag the script's folder from Finder into the Terminal window. Its location appears after `cd `.
4. Press `Enter`.

**Windows:**

1. Open the script's folder in **File Explorer**.
2. Click the address bar at the top of the window, where the folder location is shown.
3. Type `cmd` and press `Enter`. A black window opens, already in the right folder.

### Start the script

Type this and press `Enter`:

| Mac | Windows |
|---|---|
| `python3 vital_downgrade.py` | `python vital_downgrade.py` |

> On Windows, if `python` isn't found, try `py vital_downgrade.py` instead.

### Answer the setup questions (first run only)

The first time you run it, the script asks three questions. **Tip:** instead of typing a folder's location, you can drag the folder into the window and press `Enter`.

1. **Folder with the presets to check.** This is the folder with the presets you want to convert. All folders inside it are checked too.
   Vital's own preset folder is usually:
   - Mac: `Music/Vital` in your home folder
   - Windows: `Documents\Vital`
2. **Folder for the edited presets.** This is where the copies go. It must be a different folder from the first one. If it doesn't exist yet, the script creates it.
3. **Your Vital version.** This is the version of Vital you want to load the presets in, for example `1.0.7`. Press `Enter` to keep the suggested value.

Your answers are saved in a file called `vital_downgrade_config.json` next to the script, so you only answer once.

### Read the results

The script then goes through every preset and prints one line for each:

| Message | Meaning |
|---|---|
| `CONVERTED` | The preset was too new. An edited copy was saved. |
| `COPIED` | The preset already works with your version. It was copied unchanged. |
| `FAILED` | The file couldn't be read, or it isn't a Vital preset. The reason is shown in brackets. |

At the end you get a summary of how many presets were converted, copied, skipped and failed.

### Use the converted presets

Open your output folder. Load the presets from there in your older Vital, or copy them into Vital's preset folder on the computer that has the older version.

---

## Running it again

Run the same command again (`python3 MainScript.py` on Mac, `python MainScript.py` on Windows). The script uses your saved answers and doesn't ask again.

- Presets that are already in the output folder are **skipped**, so only new presets get processed.
- To redo a preset, delete its copy from the output folder and run the script again.

### Options

Add one of these after the command, for example `python3 MainScript.py --dry-run`:

| Option | What it does |
|---|---|
| `--dry-run` | Shows what would happen without saving any files. Useful for a first try. |
| `--setup` | Asks the three setup questions again, to change the folders or the Vital version. |

---

## Troubleshooting

**`command not found: python3` (Mac) or `'python' is not recognized` (Windows)**
Python isn't installed, or Windows can't find it. Go back to Step 2. On Windows, run the installer again and make sure **"Add python.exe to PATH"** is ticked, or try `py` instead of `python`.

**`can't open file ... MainScript.py: No such file or directory`**
The terminal isn't open in the script's folder. Go back to "Open a terminal in the script's folder".

**`Can't find <folder>`**
The presets folder was moved or renamed. Run the script with `--setup` and pick the folder again.

**A preset shows `FAILED`**
That file is damaged or isn't a normal Vital preset. The other presets are still processed.

**I want to stop the script while it's running**
Press `Ctrl + C`.
