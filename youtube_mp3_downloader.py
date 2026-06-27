import yt_dlp
import os

# ─────────────────────────────────────────────
#  ADD YOUR YouTube URLs HERE
# ─────────────────────────────────────────────
URLS = [
    # "https://youtu.be/..............",
    "https://www.youtube.com/watch?v=LV_wiOhO40Q&list=RDGMEMCMFH2exzjBeE_zAHHJOdxg&index=5",
    # Add as many as you want...
]

# ─────────────────────────────────────────────
#  CONFIG
# ─────────────────────────────────────────────
OUTPUT_FOLDER = "downloads"  # Folder where MP3s will be saved
AUDIO_QUALITY = "192"  # kbps: 128, 192, or 320


def download_as_mp3(urls: list[str]):
    os.makedirs(OUTPUT_FOLDER, exist_ok=True)

    ydl_opts = {
        "format": "bestaudio/best",
        "postprocessors": [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": AUDIO_QUALITY,
            }
        ],
        "outtmpl": os.path.join(OUTPUT_FOLDER, "%(title)s.%(ext)s"),
        "quiet": False,
        "ignoreerrors": True,  # Skip failed URLs instead of stopping
        "noplaylist": True,  # Download only the video, not full playlist
        "embed_metadata": True,  # Embed title, artist, etc. into MP3
    }

    print(f"\n📥 Starting download of {len(urls)} track(s) → '{OUTPUT_FOLDER}/'\n")

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        results = ydl.download(urls)

    print(f"\n✅ Done! Check the '{OUTPUT_FOLDER}' folder for your MP3s.")


if __name__ == "__main__":
    if not URLS or "VIDEO_ID_1" in URLS[0]:
        print(
            "⚠️  Please replace the placeholder URLs in the URLS list before running."
        )
    else:
        download_as_mp3(URLS)
