# Batch Video Generation System

## 1. Overview

This Python application provides a command-line interface for generating videos in batches from user-provided text prompts. It leverages a generative video model (Google's Gemini VEO 3) to create video content sequentially.

A core feature of this system is its resilience. It manages a pool of API keys and includes a fallback mechanism to automatically handle API quota errors. When a key's quota is exhausted, the system seamlessly switches to the next available key and retries the failed request, ensuring the generation process continues with minimal interruption.

## 2. Features

-   **Batch Prompt Input**: Interactively collect multiple batches of text prompts from the user via the command line.
-   **API Key Rotation**: Automatically rotates API keys when a quota limit is reached.
-   **Automatic Retry**: Retries failed requests with a new API key, ensuring no prompts are lost due to quota issues.
-   **Organized Output**: Saves generated `.mp4` video files into batch-specific folders (e.g., `Batch_1/`, `Batch_2/`).
-   **Graceful Error Handling**: Manages API errors and provides clear feedback to the user.

## 3. Requirements

-   Python 3.9+
-   Google AI Python SDK: `google-generativeai`

You can install the required library using pip:
```bash
pip install google-generativeai
```

## 4. Configuration

Before running the script, you must configure your API keys.

1.  Open the `video_generator.py` script in a text editor.
2.  Locate the `active_api_keys` list at the top of the file.
3.  Replace the placeholder values (`"YOUR_API_KEY_1"`, `"YOUR_API_KEY_2"`, etc.) with your actual Google AI API keys.

```python
# video_generator.py

# --- Configuration ---
# Replace with your actual Google AI API keys
active_api_keys = [
    "your-real-api-key-goes-here",
    "another-real-api-key-here",
    # Add as many keys as you have
]
# ...
```

**Note**: The script requires at least one valid API key to function. These keys must be associated with a Google Cloud project that has billing enabled to access the video generation models.

## 5. Usage

1.  Ensure you have configured your API keys as described above.
2.  Run the script from your terminal:
    ```bash
    python video_generator.py
    ```
3.  Follow the on-screen prompts to enter your video descriptions.
    -   Type a prompt and press `Enter`.
    -   To finish the current batch and start a new one, type `y` and press `Enter`.
    -   To finish all input and start the video generation process, type `finish` and press `Enter`.

### Example Interaction

```
--- Collecting Batch 1 ---
Enter Batch 1 Prompt 1: a majestic lion walking on a beach
Enter Batch 1 Prompt 2: a futuristic cityscape at night
Enter Batch 1 Prompt 3: y
--- Batch 1 finished ---
--- Collecting Batch 2 ---
Enter Batch 2 Prompt 1: a stop-motion animation of clay figures dancing
Enter Batch 2 Prompt 2: finish
--- All prompts collected. Starting video generation... ---

--- Processing Batch_1 ---
  > Generating video for prompt: 'a majestic lion walking on a beach' (using key ending in '...xxxx')
    - Video generation initiated. Polling for completion (this may take a while)...
    - Generation task complete.
    - SUCCESS: Video saved to Batch_1/1.mp4
  > Generating video for prompt: 'a futuristic cityscape at night' (using key ending in '...xxxx')
    - ...

--- All tasks completed. ---
```

The generated videos will be saved in the corresponding `Batch_X` folders within the same directory where the script is located.