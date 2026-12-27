# SLM: Deploying a Model on Modal

Modal is a serverless cloud for Python. You write Python, and Modal builds the container, attaches a GPU if you ask for one, and gives you a public HTTPS URL. You pay only while the code runs.

This project has two parts:

- **Model server**: an existing Modal endpoint that serves the model (OpenAI-compatible API at `/v1`).
- **UI**: `app_modal.py` hosts the Gradio chatbot (`app.py`) on Modal and calls the model endpoint.

## Step-by-step: deploy a model on Modal

### Step 1: Install and authenticate (once)
```bash
pip install modal
modal setup
```
`modal setup` opens the browser to log in and saves a token on your machine.

### Step 2: Define the container image
The image lists the libraries the model needs.
```python
import modal
image = modal.Image.debian_slim(python_version="3.12").pip_install("vllm", "huggingface_hub")
```

### Step 3: Create the App
```python
app = modal.App("slm-chatbot")
```
The App is the name that groups all your functions.

### Step 4: Store the model weights in a Volume
Download the weights once and keep them in a Volume, so cold starts don't re-download the model.
```python
vol = modal.Volume.from_name("slm-weights", create_if_missing=True)
```

### Step 5: Add secrets (e.g. a Hugging Face token)
```bash
modal secret create hf-secret HF_TOKEN=hf_xxx
```
Attach it in code with `secrets=[modal.Secret.from_name("hf-secret")]`.

### Step 6: Write the serving function
This is where you pick the GPU and the scaling behavior.
```python
@app.function(image=image, gpu="L4", volumes={"/models": vol},
              secrets=[modal.Secret.from_name("hf-secret")],
              scaledown_window=300)
@modal.web_server(8000)
def server():
    import subprocess
    subprocess.Popen("vllm serve /models/slm --port 8000 --served-model-name slm-chatbot", shell=True)
```
- `gpu="L4"` sets the hardware.
- `scaledown_window` sets how long an idle container stays warm before shutting down.
- vLLM exposes an OpenAI-compatible API at `/v1`.

> Modal's API changes between versions (e.g. `scaledown_window` was previously `container_idle_timeout`). Check this snippet against your installed version.

### Step 7: Test with a temporary URL
```bash
modal serve your_file.py
```
Hot-reload dev mode. The URL disappears when you press Ctrl+C.

### Step 8: Deploy permanently
```bash
modal deploy your_file.py
```
This gives a permanent URL that stays up after you close the terminal.

### Step 9: Verify the endpoint
```bash
curl <ENDPOINT_URL>/v1/models
```
The model name in the response (`slm-chatbot`) must match the name your client uses.

### Step 10: Deploy the UI (`app_modal.py`)
The UI is a second app that runs on CPU only and calls the model endpoint:

- Set `ENDPOINT_URL` (no trailing slash, no `/v1`) and `MODEL_NAME` in `app_modal.py`.
- `@modal.asgi_app()` serves a FastAPI app with the Gradio UI mounted on it.
- `.add_local_python_source("app")` copies `app.py` into the container.

```bash
modal serve app_modal.py     # temporary URL for testing
modal deploy app_modal.py    # permanent URL
```

### Step 11: Monitor and manage
- The Modal dashboard shows logs, containers, and cost.
- `modal app list` lists your apps.
- `modal app stop slm-chatbot` takes a deployment down.

## Key concepts

| Concept | One-line explanation |
|---|---|
| **Cold start** | The first request after idle is slow because a container and GPU must spin up. |
| **Scale to zero** | With no traffic you pay nothing. `scaledown_window` controls this. |
| **Two apps** | The GPU model server and the cheap CPU UI scale and cost separately. |
| **`serve` vs `deploy`** | `serve` is temporary and for development. `deploy` is permanent. |
| **Volume** | Persistent storage, so weights are downloaded once. |

## Demo flow
1. Show the code (Steps 2-6).
2. Run `modal serve` and open the temporary URL.
3. Run `modal deploy`, then show the permanent URL and the dashboard.
4. Chat with the bot live and point out the cold-start delay.
