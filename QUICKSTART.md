# 🚀 Quick Start Guide

## Get Your Bot Running in 5 Minutes!

### Step 1: Create Your Telegram Bot

1. Open Telegram and find [@BotFather](https://t.me/botfather)
2. Send `/newbot`
3. Choose a name (e.g., "My Video Downloader")
4. Choose a username (must end in 'bot', e.g., "myvideo_dl_bot")
5. **Copy the token** - looks like: `1234567890:ABCdefGHIjklMNOpqrsTUVwxyz`

### Step 2: Deploy to Railway

#### Option A: One-Click Deploy (Recommended)

1. Click here: [Deploy to Railway](https://railway.app/new)
2. Sign in with GitHub
3. Click "Deploy from GitHub repo"
4. Select or create this repository
5. Add environment variable:
   - **Key**: `BOT_TOKEN`
   - **Value**: Paste your bot token from Step 1
6. Click "Deploy"
7. Wait 2-3 minutes for deployment

#### Option B: Manual Deploy

1. Go to [railway.app](https://railway.app)
2. Sign up/Login
3. Click "New Project"
4. Select "Deploy from GitHub repo"
5. Authorize Railway to access your repositories
6. Select this repository
7. Go to "Variables" tab
8. Add variable:
   - Name: `BOT_TOKEN`
   - Value: Your token from @BotFather
9. Railway auto-deploys!

### Step 3: Test Your Bot

1. Open Telegram
2. Search for your bot username
3. Click "Start"
4. Send any video URL (try a YouTube link)
5. Choose quality
6. Download! 🎉

## 📱 Example Video URLs to Test

- YouTube: `https://www.youtube.com/watch?v=dQw4w9WgXcQ`
- Twitter: `https://twitter.com/user/status/123456789`
- Instagram: `https://www.instagram.com/p/ABC123/`

## ⚡ Common Issues

**Bot doesn't respond?**
- Wait 2-3 minutes after deployment
- Check Railway logs for errors
- Verify BOT_TOKEN is correct

**"File too large" error?**
- Choose lower quality (360p or 480p)
- Try audio-only option

**Download fails?**
- Some sites block bots
- Try a different URL
- Check if site is supported

## 💡 Pro Tips

1. **Audio Only**: Perfect for music videos or podcasts
2. **Best Quality**: Auto-selects highest available quality
3. **Progress Bar**: Shows real-time download status
4. **Multiple Users**: Bot handles multiple requests simultaneously

## 🔧 Local Development

Want to run locally first?

```bash
# Clone the repo
git clone https://github.com/yourusername/telegram-video-bot.git
cd telegram-video-bot

# Install dependencies
pip install -r requirements.txt

# Set your token
export BOT_TOKEN="your_token_here"

# Run!
python bot.py
```

## 📊 Railway Dashboard

After deployment, you can:
- View logs in real-time
- Monitor resource usage
- Restart the service
- Update environment variables

## 🎯 Next Steps

- ⭐ Star the repository
- 🐛 Report issues on GitHub
- 🔄 Keep bot updated with `git pull`
- 📢 Share with friends!

---

Need help? Open an issue on GitHub! 🙋‍♂️
