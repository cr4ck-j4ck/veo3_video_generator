# Batch Video Generation System with API Fallback

import os
import sys
import time
import google.generativeai as genai
from google.api_core import exceptions

# --- Configuration ---
# Replace with your actual Google AI API keys
active_api_keys = [
    "YOUR_API_KEY_1",
    "YOUR_API_KEY_2",
    "YOUR_API_KEY_3",
]
exhausted_api_keys = []
# ---------------------

def collect_prompts():
    """Collects batches of prompts from the user."""
    all_batches = []
    batch_number = 1
    while True:
        current_batch = []
        prompt_number = 1
        print(f"--- Collecting Batch {batch_number} ---")
        while True:
            prompt = input(f"Enter Batch {batch_number} Prompt {prompt_number}: ")
            if prompt.lower() == 'y':
                if current_batch:
                    all_batches.append(current_batch)
                    print(f"--- Batch {batch_number} finished ---")
                else:
                    print("Cannot finish an empty batch. Add at least one prompt or type 'finish'.")
                break
            elif prompt.lower() == 'finish':
                if current_batch:
                    all_batches.append(current_batch)
                print("--- All prompts collected. Starting video generation... ---")
                return all_batches
            else:
                current_batch.append(prompt)
                prompt_number += 1
        batch_number += 1

def generate_videos(all_batches):
    """
    Generates videos from batches of prompts, handling API key rotation for quota errors.
    """
    if not active_api_keys or all(key.startswith("YOUR_API_KEY") for key in active_api_keys):
        print("\nError: API keys not configured. Please edit the 'active_api_keys' list in the script.")
        sys.exit(1)

    for batch_idx, batch in enumerate(all_batches):
        batch_dir = f"Batch_{batch_idx + 1}"
        os.makedirs(batch_dir, exist_ok=True)
        print(f"\n--- Processing {batch_dir} ---")

        for prompt_idx, prompt in enumerate(batch):
            video_generated = False
            while not video_generated:
                if not active_api_keys:
                    print("\nFATAL: All API keys have been exhausted. Cannot continue generation.")
                    sys.exit(1)

                current_key = active_api_keys[0]
                try:
                    print(f"  > Generating video for prompt: '{prompt}' (using key ending in '...{current_key[-4:]}')")

                    genai.configure(api_key=current_key)
                    client = genai.Client()

                    operation = client.models.generate_videos(
                        model="veo-3.0-generate-preview",
                        prompt=prompt,
                        config=genai.types.GenerateVideosConfig(
                            aspect_ratio="9:16" # As specified in requirements
                        ),
                    )

                    print("    - Video generation initiated. Polling for completion (this may take a while)...")
                    while not operation.done:
                        time.sleep(20)
                        operation = client.operations.get(operation)

                    print("    - Generation task complete.")

                    if operation.result and operation.result.generated_videos:
                        generated_video = operation.result.generated_videos[0]
                        downloaded_file = client.files.download(file=generated_video.video)

                        file_path = os.path.join(batch_dir, f"{prompt_idx + 1}.mp4")
                        with open(file_path, "wb") as f:
                            f.write(downloaded_file.content)

                        print(f"    - SUCCESS: Video saved to {file_path}")
                        video_generated = True  # Exit the retry loop for this prompt
                    else:
                        print(f"    - WARNING: Generation finished but no video data was returned for prompt: '{prompt}'.")
                        break # Stop trying for this prompt

                except exceptions.ResourceExhausted:
                    print(f"    - INFO: Quota reached for key ending in '...{current_key[-4:]}'. Rotating to the next key.")
                    exhausted_api_keys.append(active_api_keys.pop(0))
                    print("    - Retrying same prompt with the new key...")
                    # The while loop continues, retrying the prompt.

                except Exception as e:
                    print(f"    - ERROR: An unexpected error occurred: {type(e).__name__} - {e}")
                    print("    - Skipping this prompt and moving to the next one.")
                    break  # Exit the retry loop for this prompt


def main():
    """Main function to run the video generation system."""
    # Phase 1: User Input & Prompt Collection
    all_batches = collect_prompts()

    if not all_batches:
        print("No prompts were entered. Exiting.")
        return

    # Phase 3: Video Generation
    generate_videos(all_batches)

    print("\n--- All tasks completed. ---")


if __name__ == "__main__":
    main()