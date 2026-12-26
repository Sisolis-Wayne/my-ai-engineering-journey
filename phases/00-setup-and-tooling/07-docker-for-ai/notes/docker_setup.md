# Docker Setup for AI Model Development

## Overview

This exercise involved configuring a Docker environment for AI model development. The objective was to create an isolated development environment, connect local Ubuntu directories to the Docker container, install and verify the necessary Python dependencies, download a pretrained model from Hugging Face, and load the model directly from the local cache.

The pretrained model used for this exercise was **DistilBERT (distilbert-base-uncased)**.

The exercise covered four major concepts:

1. Docker volume mounting.
2. Python dependency management.
3. Hugging Face model downloading.
4. Loading pretrained models using Transformers.

---

# 1. Docker Volume Mounting

### Objective

Connect directories on the Ubuntu host machine to directories inside the Docker container.

Volume mounting allows Docker containers to access files stored outside the container. This is particularly useful for AI development because datasets, pretrained models, and source code can be stored on the host machine and accessed from within the container.

### Step 1: Navigate to the project directory

Inside Ubuntu (WSL), navigate to the AI engineering project:

```bash
cd ~/ai-engineering-from-scratch
```

### Step 2: Create the Docker container with volume mounts

Run the following command:

```bash
docker run --rm -it \
-v $(pwd):/workspace \
-v ~/models:/models \
-v ~/datasets:/data \
ai-dev bash
```

### Explanation of the command

| Command | Function |
|---|---|
| `docker run` | Creates and starts a container. |
| `--rm` | Automatically removes the container when it exits. |
| `-it` | Enables interactive terminal access. |
| `-v $(pwd):/workspace` | Mounts the current project directory into `/workspace`. |
| `-v ~/models:/models` | Mounts the Ubuntu models directory into `/models`. |
| `-v ~/datasets:/data` | Mounts the Ubuntu datasets directory into `/data`. |
| `ai-dev` | Specifies the Docker image to use. |
| `bash` | Opens a Bash shell inside the container. |

### Step 3: Understand the volume mapping

The following mappings were established:

| Ubuntu host directory | Docker container directory |
|---|---|
| `~/ai-engineering-from-scratch` | `/workspace` |
| `~/models` | `/models` |
| `~/datasets` | `/data` |

This means files created or downloaded into these mounted directories are accessible from both the Ubuntu host and the Docker container.

For example, a model downloaded into `/models` inside Docker is also stored in `~/models` on Ubuntu.

### Step 4: Verify the mounted directories

Inside the Docker container, execute:

```bash
ls /workspace
ls /models
ls /data
```

These commands display the contents of the mounted directories.

**Result:** The Ubuntu project, models, and datasets directories were successfully connected to the Docker container.

---

# 2. Python Dependency Management

### Objective

Install and verify the Python libraries required for AI model development inside Docker.

The two major dependencies used were:

- **Transformers:** A Hugging Face library for working with pretrained transformer models.
- **PyTorch:** A machine learning framework used for tensor operations, neural networks, and model execution.

### Step 1: Check the Python interpreter

Inside the Docker container, execute:

```bash
python --version
```

The Python interpreter used successfully was:

```text
Python 3.12.16
```

**Important troubleshooting note:**

Initially, `python3` pointed to Python 3.10.12, while `python` pointed to Python 3.12.16.

The required Transformers and PyTorch packages were available under the Python 3.12 environment.

Therefore, `python` was used to execute the AI scripts instead of `python3`.

### Step 2: Install the dependencies

Execute:

```bash
pip install transformers torch
```

This command installs:

- `transformers`: Hugging Face's pretrained model library.
- `torch`: PyTorch, the deep learning framework.

In this exercise, both packages were already installed in the Python 3.12 environment, so pip reported that their requirements were already satisfied.

### Step 3: Verify the installed dependencies

Run:

```bash
python -c "import transformers; print(transformers.__version__)"
```

Then:

```bash
python -c "import torch; print(torch.__version__)"
```

The installed versions were:

```text
Transformers: 5.27.1
PyTorch: 2.6.0+cu124
```

### Step 4: Verify that both libraries can be imported

Execute:

```bash
python -c "import transformers, torch; print('AI dependencies are working!')"
```

Expected output:

```text
AI dependencies are working!
```

**Result:** Transformers and PyTorch were successfully verified inside the Docker environment.

---

# 3. Hugging Face Model Downloading

### Objective

Download a pretrained DistilBERT model from the Hugging Face Hub and store its files in the Ubuntu models directory through the Docker volume mount.

### Step 1: Understand the model

The model selected was:

`distilbert/distilbert-base-uncased`

DistilBERT is a smaller, computationally lighter version of BERT. It is a transformer-based language model designed to retain much of BERT's language understanding capabilities while reducing its size.

### Step 2: Import AutoModel

Inside the Docker container, use Python to import the model-loading class:

```python
from transformers import AutoModel
```

`AutoModel` is a Hugging Face class that automatically identifies and loads the appropriate model architecture from a pretrained model identifier.

### Step 3: Download the pretrained model

Execute the following Python code:

```python
from transformers import AutoModel

model = AutoModel.from_pretrained(
    "distilbert/distilbert-base-uncased",
    cache_dir="/models"
)

print("Model downloaded and loaded successfully!")
```

### Explanation

- `AutoModel`: Automatically loads the appropriate model architecture.
- `from_pretrained()`: Retrieves the pretrained model configuration and weights.
- `"distilbert/distilbert-base-uncased"`: Identifies the model on Hugging Face Hub.
- `cache_dir="/models"`: Specifies where the downloaded model files should be stored.

Because `/models` was mounted to `~/models` on Ubuntu, the downloaded model was also accessible from the host machine.

### Step 4: Verify the downloaded model files

Exit the Docker container if necessary:

```bash
exit
```

On Ubuntu, execute:

```bash
du -sh ~/models
```

The downloaded model cache occupied approximately:

```text
256M
```

To inspect the downloaded files:

```bash
find ~/models -type f
```

This verifies that the model files were stored locally.

**Result:** DistilBERT was successfully downloaded from Hugging Face Hub and cached in the Ubuntu models directory.

---

# 4. Loading Pretrained Models Using AutoModel.from_pretrained()

### Objective

Load the previously downloaded DistilBERT model from the local cache without downloading it again.

This step demonstrates how to reuse pretrained model weights stored on the local machine.

### Step 1: Create a Python script

Inside the project directory, create a Python file:

```bash
nano load_model.py
```

### Step 2: Write the model-loading code

Paste the following code:

```python
from transformers import AutoModel

model = AutoModel.from_pretrained(
    "distilbert/distilbert-base-uncased",
    cache_dir="/models",
    local_files_only=True
)

print("Model loaded from local cache!")
```

### Step 3: Understand the code

**1. Import AutoModel**

```python
from transformers import AutoModel
```

Imports the Hugging Face class responsible for loading pretrained model architectures.

**2. Load the model**

```python
model = AutoModel.from_pretrained(
```

Initializes the model using its pretrained configuration and weights.

**3. Specify the model identifier**

```python
"distilbert/distilbert-base-uncased",
```

Identifies the DistilBERT model to load.

**4. Specify the cache directory**

```python
cache_dir="/models",
```

Tells Transformers where the model cache is located.

**5. Enable local-only loading**

```python
local_files_only=True
```

Instructs Transformers to use locally available files only.

This prevents the library from attempting to download missing model files from Hugging Face Hub.

**6. Print a confirmation message**

```python
print("Model loaded from local cache!")
```

Displays a confirmation after successful model initialization.

### Step 4: Save the Python script

In Nano:

- Press `Ctrl + O` to save.
- Press `Enter` to confirm the filename.
- Press `Ctrl + X` to exit.

### Step 5: Run the script inside Docker

The project directory is mounted at `/workspace` inside the container.

If the container is running, open another Ubuntu terminal and identify its name or ID:

```bash
docker ps
```

Then execute:

```bash
docker exec -it CONTAINER_NAME python /workspace/load_model.py
```

Replace `CONTAINER_NAME` with the actual container name or ID.

### Step 6: Verify successful execution

Expected output:

```text
Model loaded from local cache!
```

This confirms that:

1. Python successfully imported Transformers.
2. The DistilBERT model files were accessible.
3. The pretrained model weights were loaded.
4. The model was loaded without downloading it again.

**Result:** DistilBERT was successfully loaded from the local Hugging Face cache inside Docker.

---

# 5. Summary of What Was Accomplished

| Task | Outcome |
|---|---|
| Docker volume mounting | Successfully connected Ubuntu directories to Docker. |
| Python dependency management | Verified Transformers 5.27.1 and PyTorch 2.6.0+cu124. |
| Hugging Face model downloading | Downloaded DistilBERT from Hugging Face Hub. |
| Local model storage | Stored approximately 256 MB of model cache in `~/models`. |
| Model loading | Successfully loaded DistilBERT using `AutoModel.from_pretrained()`. |
| Offline model loading | Successfully loaded the model with `local_files_only=True`. |

## 6. Key Concepts Learned

**Docker Volume Mounting:** Allows containers to access persistent files and directories on the host machine.

**Dependency Management:** Ensures the required libraries and frameworks are installed in the correct Python environment.

**Pretrained Models:** Models that have already been trained on large datasets and can be reused for downstream machine learning tasks.

**Hugging Face Hub:** A platform for discovering, downloading, and sharing machine learning models.

**AutoModel:** A Transformers class that automatically loads the appropriate pretrained model architecture.

**Model Caching:** Stores downloaded model files locally to avoid repeatedly downloading them.

**Local-Only Loading:** Allows pretrained models to be loaded from local storage without requiring an internet connection.

## Conclusion

This exercise established a functional Docker-based environment for AI model development. Ubuntu directories were mounted into Docker, the required Python dependencies were verified, and a pretrained DistilBERT model was downloaded from Hugging Face Hub.

The model was subsequently loaded from the local cache using `AutoModel.from_pretrained()` with `local_files_only=True`.

This provides a foundation for further experimentation with transformer architectures, tokenization, embeddings, and natural language processing (NLP).