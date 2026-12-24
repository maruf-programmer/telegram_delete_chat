import asyncio
from telethon import TelegramClient
from telethon.tl.functions.stories import SendStoryRequest
from telethon.tl.types import (
    InputMediaUploadedPhoto,
    InputMediaUploadedDocument,
    DocumentAttributeVideo,
    InputPrivacyValueAllowAll,
    InputPeerSelf
)

# my.telegram.org dan olingan ma'lumotlarni shu yerga qo'ying
API_ID = 1234567  # o'zingizning raqamingiz
API_HASH = "        "  #API_HASH ni shu yerga qo'ying

# Hikoya qilib qo'yiladigan fayl manzili va matni
MEDIA_PATH = "1224.mov"  # yoki "video.mp4"
CAPTION = "Noutbukdan Python orqali joylandi!"
IS_VIDEO = True  # Agar video bo'lsa True qiling

async def main():
    async with TelegramClient("story_session", API_ID, API_HASH) as client:
        print("Fayl Telegram serveriga yuklanmoqda...")
        uploaded_file = await client.upload_file(MEDIA_PATH)

        if IS_VIDEO:
            media = InputMediaUploadedDocument(
                file=uploaded_file,
                mime_type="video/quicktime",
                attributes=[
                    DocumentAttributeVideo(
                        duration=10,  # Video davomiyligi (soniyada)
                        w=1080,       # Kengligi
                        h=1920,       # Balandligi
                        supports_streaming=True
                    )
                ]
            )
        else:
            media = InputMediaUploadedPhoto(file=uploaded_file)

        result = await client(SendStoryRequest(
            peer=InputPeerSelf(),  # O'zingizning profilingizga
            media=media,
            caption=CAPTION,
            privacy_rules=[InputPrivacyValueAllowAll()],  # Hamma ko'ra oladi
            period=86400  # 24 soat (86400 soniya)
        ))

        print("Hikoya muvaffaqiyatli joylandi!")

if __name__ == "__main__":
    asyncio.run(main())