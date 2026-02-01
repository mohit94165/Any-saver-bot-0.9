# 🎬 Telegram Video Downloader Bot

A powerful Telegram bot that downloads videos from various platforms with quality selection, audio extraction, and real-time progress tracking.

## ✨ Features

- 📥 Download videos from YouTube, Twitter, Instagram, Facebook, TikTok, and more
- 🎵 Extract audio-only (MP3 format)
- 📊 Multiple quality options (360p, 480p, 720p, 1080p, Best)
- 📈 Real-time download progress bar
- 🚀 Upload progress tracking
- 🎯 User-friendly interface with inline buttons
- 💾 Automatic file cleanup

## 🛠️ Supported Platforms

- YouTube
- Twitter/X
- Instagram
- Facebook
- TikTok
- Reddit
- Vimeo
- Dailymotion
- And 1000+ more sites supported by yt-dlp

## 📋 Prerequisites

- Python 3.11+
- Telegram Bot Token (from [@BotFather](https://t.me/botfather))
- Railway account (for deployment)
- GitHub account

## 🚀 Local Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/telegram-video-bot.git
   cd telegram-video-bot
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Install FFmpeg**
   - **Ubuntu/Debian:**
     ```bash
     sudo apt-get update
     sudo apt-get install ffmpeg
     ```
   - **macOS:**
     ```bash
     brew install ffmpeg
     ```
   - **Windows:** Download from [ffmpeg.org](https://ffmpeg.org/download.html)

4. **Set up environment variable**
   ```bash
   export BOT_TOKEN="your_telegram_bot_token_here"
   ```

5. **Run the bot**
   ```bash
   python bot.py
   ```

## 🚂 Deploy to Railway

### Method 1: Deploy from GitHub

1. **Create a new GitHub repository** and push this code

2. **Go to [Railway](https://railway.app/)**

3. **Click "New Project"** → "Deploy from GitHub repo"

4. **Select your repository**

5. **Add environment variable:**
   - Key: `BOT_TOKEN`
   - Value: Your Telegram bot token from @BotFather

6. **Deploy!** Railway will automatically detect the Dockerfile and deploy

### Method 2: Deploy with Railway CLI

1. **Install Railway CLI**
   ```bash
   npm i -g @railway/cli
   ```

2. **Login to Railway**
   ```bash
   railway login
   ```

3. **Initialize project**
   ```bash
   railway init
   ```

4. **Add environment variable**
   ```bash
   railway variables set BOT_TOKEN=your_bot_token_here
   ```

5. **Deploy**
   ```bash
   railway up
   ```

## 🤖 Getting a Telegram Bot Token

1. Open Telegram and search for [@BotFather](https://t.me/botfather)
2. Send `/newbot` command
3. Follow the instructions to create your bot
4. Copy the bot token provided
5. Use this token in your environment variables

## 📖 Usage

1. **Start the bot** - Send `/start` to your bot
2. **Send a video URL** - Paste any supported video link
3. **Choose quality** - Select from audio-only or video quality options
4. **Wait for download** - Watch the progress bar
5. **Receive your file** - Get your downloaded video/audio!

## 🎮 Bot Commands

- `/start` - Start the bot and see welcome message
- `/help` - Get help and usage instructions

## 📁 Project Structure

```
telegram-video-bot/
├── bot.py              # Main bot code
├── requirements.txt    # Python dependencies
├── Dockerfile         # Docker configuration
├── railway.json       # Railway deployment config
├── .gitignore        # Git ignore rules
└── README.md         # This file
```

## ⚙️ Configuration

### Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `BOT_TOKEN` | Your Telegram bot token | ✅ Yes |

### Quality Options

- **Audio Only**: Extracts MP3 audio (192kbps)
- **360p**: Low quality, small file size
- **480p**: Standard quality
- **720p**: HD quality
- **1080p**: Full HD quality
- **Best Quality**: Highest available quality

## 🔒 File Size Limits

Telegram has a 50MB file size limit for bots. If a video exceeds this:
- The bot will notify you
- Try selecting a lower quality option
- Consider using audio-only mode

## 🐛 Troubleshooting

### Bot doesn't respond
- Check if BOT_TOKEN is set correctly
- Verify the bot is running (check Railway logs)
- Ensure you've started a chat with the bot

### Download fails
- Some sites may block automated downloads
- Check if the URL is accessible
- Try a different quality option

### "File too large" error
- The video exceeds 50MB
- Select a lower quality (480p or 360p)
- Use audio-only mode

## 🛡️ Error Handling

The bot includes comprehensive error handling:
- Invalid URL detection
- Download failure notifications
- File size limit checks
- Automatic cleanup of temporary files
- Session expiration handling

## 📊 Performance

- Downloads are processed asynchronously
- Progress updates every 2 seconds (to avoid rate limits)
- Automatic file cleanup after upload
- Supports multiple concurrent users

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see below:

```
MIT License

Copyright (c) 2026

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## ⚠️ Disclaimer

This bot is for educational purposes only. Users are responsible for complying with the terms of service of video platforms and copyright laws. The developers are not responsible for any misuse of this bot.

## 🙏 Acknowledgments

- [python-telegram-bot](https://github.com/python-telegram-bot/python-telegram-bot) - Telegram Bot API wrapper
- [yt-dlp](https://github.com/yt-dlp/yt-dlp) - Video downloader
- [FFmpeg](https://ffmpeg.org/) - Media processing

## 📧 Support

If you encounter any issues or have questions:
- Open an issue on GitHub
- Check existing issues for solutions
- Read the troubleshooting section above

## 🌟 Star History

If you find this project useful, please consider giving it a star! ⭐

---

Made with ❤️ by the community
