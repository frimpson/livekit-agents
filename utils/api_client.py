import os
import aiohttp
from typing import Dict, Any, Optional
from dotenv import load_dotenv

load_dotenv()

API_BASE_URL = os.getenv("API_BASE_URL", "http://localhost:3000")


class APIClient:
    def __init__(self):
        self.base_url = API_BASE_URL
        self.session: Optional[aiohttp.ClientSession] = None
        self.auth = aiohttp.BasicAuth(
            os.getenv("API_USERNAME", "testuser"),
            os.getenv("API_PASSWORD", "test_password"),
        )

    async def __aenter__(self):
        self.session = aiohttp.ClientSession()
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        if self.session:
            await self.session.close()

    async def get_immytalk_agent_context(
        self, course_id: int, lesson_id: int, user_id: str
    ) -> Dict[str, Any]:
        """
        Fetch agent context from the API.

        Args:
            course_id: The course ID
            lesson_id: The lesson ID
            user_id: The user ID

        Returns:
            Dict containing all agent context information
        """
        if not self.session:
            raise RuntimeError("API client session not initialized")

        url = f"{self.base_url}/immy-app/immy-talk/agent-context"
        payload = {"courseId": course_id, "lessonId": lesson_id, "userId": user_id}

        async with self.session.get(url, params=payload, auth=self.auth) as response:
            response.raise_for_status()
            return await response.json()
