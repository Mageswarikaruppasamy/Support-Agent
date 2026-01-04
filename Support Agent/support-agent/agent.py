from dotenv import load_dotenv

from livekit import agents
from livekit.agents import AgentSession, Agent, RoomInputOptions
from livekit.plugins import bey
from livekit.plugins import (
    google,
    deepgram,
    noise_cancellation,
    silero
)
from livekit.plugins.turn_detector.multilingual import MultilingualModel

load_dotenv(".env.local")

class Assistant(Agent):
    def __init__(self) -> None:
        super().__init__(
            instructions="You are helpful voice AI assistant. ")

async def entrypoint(ctx: agents.JobContext):
    session = AgentSession(
        stt=deepgram.STT(model="nova-3", language="multi"),
        llm = google.LLM(
            model="models/gemini-flash-latest",
            temperature=0.2,
            max_output_tokens=80
        ),
        tts=deepgram.TTS(),
        vad=None,
        turn_detection=None
    )

    avatar = bey.AvatarSession(
        avatar_id="70b1b917-ed16-4531-bb6c-b0bdb79449b4",  # ID of the Beyond Presence avatar to use
    )

    # Start the avatar and wait for it to join
    await avatar.start(session, room=ctx.room)


    await session.start(
        room=ctx.room,
        agent=Assistant(),
        room_input_options=RoomInputOptions(
            noise_cancellation=noise_cancellation.BVC(),
            close_on_disconnect=False,
        ),
    )

    await session.generate_reply(
        instructions="Greet the user as customer service representative. Speak english and give responses in 2 - 3 lines."
    )

if __name__ == "__main__":
    agents.cli.run_app(agents.WorkerOptions(entrypoint_fnc=entrypoint))