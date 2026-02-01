import os
import re
import asyncio
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, CallbackQueryHandler, ContextTypes, filters
import yt_dlp
import time

# Bot token from environment variable
BOT_TOKEN = os.getenv('BOT_TOKEN')

# Store download info temporarily
download_cache = {}

class DownloadProgress:
    def __init__(self, chat_id, message_id, bot):
        self.chat_id = chat_id
        self.message_id = message_id
        self.bot = bot
        self.last_update = 0
        
    async def update_progress(self, d):
        if d['status'] == 'downloading':
            current_time = time.time()
            # Update every 2 seconds to avoid hitting rate limits
            if current_time - self.last_update < 2:
                return
                
            self.last_update = current_time
            
            try:
                percent = d.get('_percent_str', '0%').strip()
                downloaded = d.get('_downloaded_bytes_str', '0B').strip()
                total = d.get('_total_bytes_str', 'Unknown').strip()
                speed = d.get('_speed_str', 'N/A').strip()
                eta = d.get('_eta_str', 'N/A').strip()
                
                progress_text = (
                    f"📥 <b>Downloading...</b>\n\n"
                    f"Progress: {percent}\n"
                    f"Downloaded: {downloaded} / {total}\n"
                    f"Speed: {speed}\n"
                    f"ETA: {eta}"
                )
                
                await self.bot.edit_message_text(
                    chat_id=self.chat_id,
                    message_id=self.message_id,
                    text=progress_text,
                    parse_mode='HTML'
                )
            except Exception as e:
                print(f"Progress update error: {e}")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Send welcome message"""
    welcome_text = (
        "🎬 <b>Video Downloader Bot</b>\n\n"
        "Send me any video URL and I'll download it for you!\n\n"
        "<b>Supported sites:</b>\n"
        "• YouTube\n"
        "• Twitter/X\n"
        "• Instagram\n"
        "• Facebook\n"
        "• TikTok\n"
        "• And many more!\n\n"
        "Just send me a link to get started! 🚀"
    )
    await update.message.reply_text(welcome_text, parse_mode='HTML')

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Send help message"""
    help_text = (
        "📖 <b>How to use:</b>\n\n"
        "1. Send me a video URL\n"
        "2. Choose video quality or audio-only\n"
        "3. Wait for download to complete\n"
        "4. Receive your file!\n\n"
        "💡 <b>Tips:</b>\n"
        "• Higher quality = larger file size\n"
        "• Audio-only extracts just the sound\n"
        "• Some sites may have restrictions"
    )
    await update.message.reply_text(help_text, parse_mode='HTML')

def is_valid_url(url):
    """Check if URL is valid"""
    regex = re.compile(
        r'^(?:http|ftp)s?://'
        r'(?:(?:[A-Z0-9](?:[A-Z0-9-]{0,61}[A-Z0-9])?\.)+(?:[A-Z]{2,6}\.?|[A-Z0-9-]{2,}\.?)|'
        r'localhost|'
        r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})'
        r'(?::\d+)?'
        r'(?:/?|[/?]\S+)$', re.IGNORECASE)
    return re.match(regex, url) is not None

async def get_video_info(url):
    """Get video information"""
    ydl_opts = {
        'quiet': True,
        'no_warnings': True,
        'extract_flat': False,
    }
    
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)
            return info
    except Exception as e:
        print(f"Error getting video info: {e}")
        return None

async def handle_url(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle incoming URL"""
    url = update.message.text.strip()
    
    if not is_valid_url(url):
        await update.message.reply_text("❌ Please send a valid URL!")
        return
    
    status_msg = await update.message.reply_text("🔍 Analyzing video...")
    
    # Get video info
    info = await get_video_info(url)
    
    if not info:
        await status_msg.edit_text("❌ Failed to fetch video info. Please check the URL and try again.")
        return
    
    title = info.get('title', 'Unknown')[:50]
    duration = info.get('duration', 0)
    
    # Store in cache
    cache_key = f"{update.effective_chat.id}_{int(time.time())}"
    download_cache[cache_key] = {'url': url, 'info': info}
    
    # Create quality options
    keyboard = [
        [
            InlineKeyboardButton("🎵 Audio Only", callback_data=f"audio_{cache_key}"),
        ],
        [
            InlineKeyboardButton("📱 360p", callback_data=f"360_{cache_key}"),
            InlineKeyboardButton("📺 480p", callback_data=f"480_{cache_key}"),
        ],
        [
            InlineKeyboardButton("🎬 720p", callback_data=f"720_{cache_key}"),
            InlineKeyboardButton("🎥 1080p", callback_data=f"1080_{cache_key}"),
        ],
        [
            InlineKeyboardButton("🌟 Best Quality", callback_data=f"best_{cache_key}"),
        ]
    ]
    
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    duration_str = f"{duration // 60}:{duration % 60:02d}" if duration else "Unknown"
    
    await status_msg.edit_text(
        f"✅ <b>Video Found!</b>\n\n"
        f"📝 Title: {title}\n"
        f"⏱ Duration: {duration_str}\n\n"
        f"Select quality:",
        parse_mode='HTML',
        reply_markup=reply_markup
    )

async def download_video(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Download video based on quality selection"""
    query = update.callback_query
    await query.answer()
    
    data = query.data.split('_', 1)
    quality = data[0]
    cache_key = data[1]
    
    if cache_key not in download_cache:
        await query.edit_message_text("❌ Session expired. Please send the URL again.")
        return
    
    url = download_cache[cache_key]['url']
    info = download_cache[cache_key]['info']
    
    # Update message
    status_msg = await query.edit_message_text("⏳ Preparing download...")
    
    # Download directory
    download_dir = f"/tmp/{update.effective_chat.id}"
    os.makedirs(download_dir, exist_ok=True)
    
    # Configure download options
    output_template = f"{download_dir}/%(title)s.%(ext)s"
    
    ydl_opts = {
        'outtmpl': output_template,
        'progress_hooks': [],
    }
    
    # Set format based on quality
    if quality == 'audio':
        ydl_opts['format'] = 'bestaudio/best'
        ydl_opts['postprocessors'] = [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }]
    elif quality == 'best':
        ydl_opts['format'] = 'bestvideo+bestaudio/best'
        ydl_opts['merge_output_format'] = 'mp4'
    else:
        height = quality
        ydl_opts['format'] = f'bestvideo[height<={height}]+bestaudio/best[height<={height}]'
        ydl_opts['merge_output_format'] = 'mp4'
    
    # Create progress tracker
    progress = DownloadProgress(
        query.message.chat_id,
        query.message.message_id,
        context.bot
    )
    ydl_opts['progress_hooks'] = [lambda d: asyncio.create_task(progress.update_progress(d))]
    
    try:
        # Download
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        
        # Find downloaded file
        files = os.listdir(download_dir)
        if not files:
            await status_msg.edit_text("❌ Download failed. File not found.")
            return
        
        filepath = os.path.join(download_dir, files[0])
        file_size = os.path.getsize(filepath)
        
        # Check file size (Telegram limit is 50MB for bots without premium)
        if file_size > 50 * 1024 * 1024:
            await status_msg.edit_text(
                "❌ File too large (>50MB). Telegram bots can't send files larger than 50MB.\n"
                "Try a lower quality option."
            )
            os.remove(filepath)
            return
        
        # Upload to Telegram
        await status_msg.edit_text("📤 <b>Uploading to Telegram...</b>", parse_mode='HTML')
        
        # Send as audio or video
        if quality == 'audio':
            with open(filepath, 'rb') as audio_file:
                await context.bot.send_audio(
                    chat_id=update.effective_chat.id,
                    audio=audio_file,
                    title=info.get('title', 'Audio'),
                    performer=info.get('uploader', 'Unknown'),
                    caption=f"🎵 {info.get('title', 'Audio')[:100]}"
                )
        else:
            with open(filepath, 'rb') as video_file:
                await context.bot.send_video(
                    chat_id=update.effective_chat.id,
                    video=video_file,
                    caption=f"🎬 {info.get('title', 'Video')[:100]}\n📊 Quality: {quality}p" if quality != 'best' else f"🎬 {info.get('title', 'Video')[:100]}\n📊 Best Quality",
                    supports_streaming=True
                )
        
        await status_msg.edit_text("✅ <b>Done!</b> Enjoy your file! 🎉", parse_mode='HTML')
        
        # Cleanup
        os.remove(filepath)
        del download_cache[cache_key]
        
    except Exception as e:
        error_msg = str(e)
        await status_msg.edit_text(f"❌ Download error: {error_msg[:200]}")
        print(f"Download error: {e}")
        
        # Cleanup
        if os.path.exists(download_dir):
            for file in os.listdir(download_dir):
                try:
                    os.remove(os.path.join(download_dir, file))
                except:
                    pass

def main():
    """Start the bot"""
    if not BOT_TOKEN:
        print("Error: BOT_TOKEN environment variable not set!")
        return
    
    # Create application
    application = Application.builder().token(BOT_TOKEN).build()
    
    # Add handlers
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_url))
    application.add_handler(CallbackQueryHandler(download_video))
    
    # Start bot
    print("Bot started! 🚀")
    application.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == '__main__':
    main()
