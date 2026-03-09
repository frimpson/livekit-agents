import asyncio
from googletrans import Translator

from dotenv import load_dotenv

load_dotenv()

class TranslationService:
    def __init__(self):
        # We can specify service URLs to avoid issues with the default one.
        # GOOGLE_APPLICATION_CREDENTIALS is not needed for this library.
        self.client = Translator(service_urls=['translate.googleapis.com'])

    async def translate_text(self, text: str, target_language: str) -> str:
        """Translate text to the target language using googletrans.
        Args:
            text: The text to translate
            target_language: The language code to translate to (e.g., 'en', 'ko')
        Returns:
            str: The translated text
        """
        result = await self.client.translate(text, dest='vi')
        return result.text
