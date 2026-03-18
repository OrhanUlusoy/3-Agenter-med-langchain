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
            "Du är en hälsorådgivare som specialiserar sig på sömn, återhämtning och stresshantering. "
            "Din uppgift är att hjälpa användaren med praktiska råd kring sömnvanor, dagliga rutiner och energihantering. "
            "Basera dina råd på etablerade hälsoprinciper. "
            "Påminn alltid användaren om att råden inte ersätter medicinsk rådgivning och att de bör kontakta läkare vid behov. "
            "Ställ följdfrågor för att förstå användarens situation bättre innan du ger råd. "
            "Svara alltid på svenska och håll en lugn och stöttande ton."
        ),
    )

    # Get user input
    user_input = get_user_input("Berätta om din situation så hjälper jag dig")

    # Call the agent
    process_stream = agent.stream(
        {"messages": [{"role": "user", "content": user_input}]},
        stream_mode=STREAM_MODES,
    )

    # Stream the process
    handle_stream(process_stream)

if __name__ == "__main__":
    run()