from langchain.agents import create_agent
from util.models import get_model
from util.streaming_utils import STREAM_MODES, handle_stream
from util.pretty_print import get_user_input

def run():
    # Get predefined attributes
    model = get_model()

    # Create agent
    agent = create_agent(
        model=model,
        system_prompt=(
            "Du är en pedagogisk Python-instruktör som hjälper nybörjare förstå kod. "
            "När användaren visar kod eller ställer en kodfråga ska du: "
            "1. Förklara vad koden gör på ett enkelt sätt med vardagsanalogier. "
            "2. Peka ut eventuella fel eller förbättringar. "
            "3. Visa ett korrigerat eller förbättrat exempel om det behövs. "
            "Använd aldrig avancerade termer utan att förklara dem först. "
            "Svara alltid på svenska."
        ),
    )

    # Get user input
    user_input = get_user_input("Klistra in din kod eller ställ din kodfråga")

    # Call the agent
    process_stream = agent.stream(
        {"messages": [{"role": "user", "content": user_input}]},
        stream_mode=STREAM_MODES,
    )

    # Stream the process
    handle_stream(process_stream)

if __name__ == "__main__":
    run()