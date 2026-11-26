import os
from dotenv import load_dotenv

# import namespaces for async
import asyncio
from openai import AsyncOpenAI
from azure.identity import DefaultAzureCredential, get_bearer_token_provider


async def main(): 

    # Clear the console
    os.system('cls' if os.name == 'nt' else 'clear')

    try:
        # Get configuration settings 
        load_dotenv()
        azure_openai_endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
        model_deployment = os.getenv("MODEL_DEPLOYMENT")
        if not model_deployment:
                    raise ValueError("Set MODEL_DEPLOYMENT to your Azure model deployment name in .env or the environment.")
        
        # Initialize an async OpenAI client
        token_provider = get_bearer_token_provider(
            DefaultAzureCredential(),
            "https://ai.azure.com/.default"
        )

        async_client = AsyncOpenAI(base_url = azure_openai_endpoint, api_key=token_provider) # type: ignore
        

        # Track responses
        last_response_id = None

        # Loop until the user wants to quit
        while True:
            input_text = input('\nEnter a prompt (or type "quit" to exit): ')
            if input_text.lower() == "quit":
                break
            if len(input_text) == 0:
                print("Please enter a prompt.")
                continue

            # Await an asynchronous response
            response= await async_client.responses.create( # type: ignore
                 model = model_deployment,
                 instructions = "You are a helpful AI assistant that answers questions and provides information.",
                 input = input_text,
                 previous_response_id = last_response_id
            )
            assistant_text = response.output_text
            print("Assistant:", assistant_text)
            last_response_id = response.id

    except Exception as ex:
        print(ex)

    finally:
        # Close the async client session
        await async_client.close() # type: ignore


if __name__ == '__main__': 
    asyncio.run(main())
