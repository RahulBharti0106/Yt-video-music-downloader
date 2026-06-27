# YouTube MP3 Downloader

A simple Python script that downloads YouTube videos as MP3 files using `yt_dlp`.
(Just a random python script project)

## Features

- Downloads one or more YouTube URLs
- Converts audio to MP3
- Saves files in a `downloads` folder
- Supports custom audio quality
- Skips failed URLs instead of stopping the whole batch

## Requirements

Make sure you have Python installed.

Install the required package:

```bash
pip install yt-dlp
```

You may also need FFmpeg installed on your system for audio conversion.

## Usage

1. Open the file `youtube_mp3_downloader.py`
2. Add your YouTube links to the `URLS` list
3. Run the script:

```bash
python youtube_mp3_downloader.py
```

Downloaded MP3 files will be saved in the `downloads` folder.

## Configuration

You can change the output folder and audio quality in the script:

- `OUTPUT_FOLDER`: folder where MP3 files are saved
- `AUDIO_QUALITY`: MP3 bitrate (for example `128`, `192`, or `320`)

## Example

```python
URLS = [
    "https://www.youtube.com/watch?v=VIDEO_ID"
]
```

## Notes

- The script uses `noplaylist: True`, so it downloads the video itself rather than a full playlist.
- If a URL fails, the script continues with the others.
