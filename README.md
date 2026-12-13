# Luma: Phase 2 Cloud AI Agent & Backend

The Luma backend, built with FastAPI, LangGraph and Postgres. It serves the mobile app and the ESP32 device.

> Work in progress. This README covers one thing: getting the project running on your machine.

---

## What you need

| Tool | Why |
|---|---|
| **Git** | To clone the repo |
| **uv** | Installs Python and all dependencies for you |
| **A Postgres database** | Supabase, Neon, or a connection string from the project owner |
| **A Firebase service account file** | Ask the project owner, or create your own (see step 5) |

You do **not** need to install Python yourself. `uv` does it.

---

## Setup

### Step 0: Check your tools

**Git**
```bash
git --version
```
If you get `command not found`, install it from [git-scm.com](https://git-scm.com) (Windows) or run `sudo apt install git` (Linux / WSL).

**uv**
```bash
# Linux / macOS / WSL
curl -LsSf https://astral.sh/uv/install.sh | sh

# Windows (PowerShell)
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```
After installing, **close your terminal and open a new one**, then check:
```bash
uv --version
```
If it prints a version number, you're good. If the install command fails, check the [uv installation page](https://docs.astral.sh/uv/getting-started/installation/), since the commands can change.

### Step 1: Clone the repo

```bash
git clone <repo-url>
cd Luma
ls
```
You should see `pyproject.toml`, `env.example` and `app` in the list. If you don't, you're in the wrong folder. `cd` into the folder that `git clone` created.

### Step 2: Install the dependencies

```bash
uv sync --extra dev
```
This creates a `.venv` folder, downloads the right Python version if needed, and installs every package. The first run can take a few minutes. It ends with a summary of the installed packages.

You do **not** need to activate the virtual environment. Start every command with `uv run` and it uses `.venv` automatically.

### Step 3: Create the local folders

```bash
mkdir -p data secrets
```
These folders are not tracked by Git, so they won't exist after you clone.

### Step 4: Create your `.env` file

```bash
cp env.example .env
```
Open it:
```bash
nano .env        # or: code .env   (if you use VS Code)
```

Fill in **only these two lines** for now. Leave everything else empty.

#### `DATABASE_URL`

The value must look like this:
```
DATABASE_URL="postgresql+asyncpg://USER:PASSWORD@HOST:5432/DBNAME"
```

**Easiest option:** ask the project owner for it over a private channel (not a public group). Then the whole team uses the same database.

**If you want your own database** (for testing only):
- **Supabase:** create a project, go to *Project Settings → Database*, and copy the connection string (URI).
- **Neon:** create a project, click *Connect*, and copy the connection string.

After copying it, make **three changes**:
1. Change the start from `postgresql://` to `postgresql+asyncpg://`.
2. Replace the password placeholder (for example `[YOUR-PASSWORD]`) with your real password. If it has special characters, URL-encode them: `@` becomes `%40` and `#` becomes `%23`.
3. If the URL contains `?sslmode=require` (Neon), change it to `?ssl=require`.

Button names on Supabase and Neon change from time to time. If you can't find them, search their dashboard for "connection string".

#### `FIREBASE_CREDENTIALS_PATH`

Leave it as it is:
```
FIREBASE_CREDENTIALS_PATH="./secrets/firebase-adminsdk.json"
```
The file itself goes in that location (step 5).

### Step 5: Add the Firebase key file

This file is secret. **The easiest way is to ask the project owner for it** and save it as:
```
secrets/firebase-adminsdk.json
```

To create your own instead: Firebase Console → create a project → ⚙️ *Project settings* → *Service accounts* tab → *Generate new private key*. Rename the downloaded file and put it in `secrets/`.

> **Never commit `.env` or anything in `secrets/`.** Make sure your `.gitignore` contains:
> ```
> .env
> secrets/
> data/
> .venv/
> ```

### Step 6: Start the server

```bash
uv run uvicorn app.main:app --reload
```
You should see something like:
```
Uvicorn running on http://127.0.0.1:8000
Application startup complete.
```
Leave this terminal open.

### Step 7: Check that it works

Open your browser:
- <http://localhost:8000/api/v1/health> should show `{"status":"ok"}`
- <http://localhost:8000/docs> shows the interactive API docs (Swagger)

If you run it inside WSL, `localhost` still works from Windows.

---

## Troubleshooting

| Problem | Cause and fix |
|---|---|
| `uv: command not found` | You didn't open a new terminal after installing uv |
| `pyproject.toml not found` | You're not in the `Luma` folder. Run `cd Luma` |
| `ModuleNotFoundError: app` | Run the command from the main `Luma` folder and use `uv run` |
| `uv sync` fails while building the package | `app/__init__.py` must exist (it can be empty) |
| `Field required` or an error about `database_url` on startup | `.env` is missing, it isn't in the `Luma` folder, or a variable name is wrong |
| Database connection error | The URL is wrong, or the password has special characters that need encoding (see step 4) |
| `Address already in use` | Port 8000 is busy. Start with `--port 8001` |