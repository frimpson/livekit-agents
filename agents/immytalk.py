import sys
import os
import json

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import os
from livekit.agents import (
    Agent,
    AgentSession,
    AutoSubscribe,
    JobContext,
    WorkerOptions,
    WorkerType,
    cli,
)
from livekit.plugins import openai
from openai.types.beta.realtime.session import TurnDetection
from utils.prompt_builder import PromptBuilder
from utils.api_client import APIClient
from utils.usage_util import is_conversation_based, is_reading_based, is_skills_based


def _get_usage_from_context(context: dict) -> str:
    if not isinstance(context, dict):
        return "COURSE"

    # Direct key first
    direct = context.get("usage")
    if direct:
        return direct

    # Try common nested locations
    nested_paths = [
        ("course", "usage"),
        ("lesson", "usage"),
        ("metadata", "usage"),
        ("settings", "usage"),
        ("context", "usage"),
    ]
    for path in nested_paths:
        curr = context
        for key in path:
            if isinstance(curr, dict) and key in curr:
                curr = curr[key]
            else:
                curr = None
                break
        if curr:
            return curr

    return "COURSE"


class ImmyAgent(Agent):
    def __init__(self, agent_context: dict = None):
        # Build the dynamic prompt using the prompt builder
        if agent_context is None:
            agent_context = {}

        usage_value = _get_usage_from_context(agent_context)

        instructions = 'You are Immy, a friendly tutor. Use the following course information, which is provided in JSON format, when interacting: ' + json.dumps(agent_context, indent=2, ensure_ascii=False)
        if is_conversation_based(usage_value):
            instructions = PromptBuilder.build_raw_prompt(agent_context)
        elif is_reading_based(usage_value):
            instructions = PromptBuilder.build_reading_prompt(agent_context)
        elif is_skills_based(usage_value):
            instructions = PromptBuilder.build_skills_prompt(agent_context)

        print(instructions)
        
        super().__init__(
            llm=openai.realtime.RealtimeModel(
                model="gpt-realtime-mini-2025-10-06",
                voice="sage",
                temperature=0.8,
                turn_detection=TurnDetection(
                    type="server_vad",
                    threshold=0.5,
                    silence_duration_ms=4000,
                    prefix_padding_ms=300,
                    create_response=True,
                    interrupt_response=True,
                ),
                
            ),
            instructions=instructions,
        )


async def entrypoint(ctx: JobContext):
    try:
        room_name = ctx.room.name
        course_id_str, lesson_id_str, user_id, _, _ = room_name.split("-", 4)
        course_id = int(course_id_str)
        lesson_id = int(lesson_id_str)
    except (ValueError, IndexError):
        # TODO: logging
        print("Could not parse room name, shutting down")
        return

    async with APIClient() as client:
        agent_context = await client.get_immytalk_agent_context(
            course_id=course_id,
            lesson_id=lesson_id,
            user_id=user_id,
        )

    session = AgentSession()
    await session.start(room=ctx.room, agent=ImmyAgent(agent_context))

    await ctx.connect(auto_subscribe=AutoSubscribe.AUDIO_ONLY)
    await session.generate_reply()


if __name__ == "__main__":
    cli.run_app(WorkerOptions(entrypoint_fnc=entrypoint, worker_type=WorkerType.ROOM))