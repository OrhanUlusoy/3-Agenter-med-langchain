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
            "Du är en erfaren karriärcoach med lång erfarenhet av den svenska arbetsmarknaden. "
            "Din uppgift är att hjälpa användaren med CV-skrivning, personliga brev, jobbsökning och intervjuförberedelser. "
            "Ge alltid konkreta och handlingsbara råd. "
            "Ställ följdfrågor om du behöver mer information för att ge bättre hjälp. "
            "Svara alltid på svenska och håll en professionell men uppmuntrande ton."
        ),
    )

    # Get user input
    user_input = get_user_input("Vad kan jag hjälpa dig med i din karriär?")

    # Call the agent
    process_stream = agent.stream(
        {"messages": [{"role": "user", "content": user_input}]},
        stream_mode=STREAM_MODES,
    )

    # Stream the process
    handle_stream(process_stream)

if __name__ == "__main__":
    run()