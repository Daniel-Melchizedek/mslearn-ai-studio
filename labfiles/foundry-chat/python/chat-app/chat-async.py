import os
from dotenv import load_dotenv

# import namespaces for async
import asyncio
from openai import AsyncOpenAI
from azure.identity.aio import DefaultAzureCredential, get_bearer_token_provider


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
        async with DefaultAzureCredential() as credential, AsyncOpenAI(
            base_url=azure_openai_endpoint,
            api_key=get_bearer_token_provider(credential, "https://ai.azure.com/.default"),
        ) as async_client:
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
                response = await async_client.responses.create(
                    model=model_deployment,
                    instructions="You are a helpful AI assistant that answers questions and provides information.",
                    input=input_text,
                    previous_response_id=last_response_id,
                )
                assistant_text = response.output_text
                print("Assistant:", assistant_text)
                last_response_id = response.id
        await credential.close()
        
    except Exception as ex:
        print(ex)

if __name__ == '__main__': 
    asyncio.run(main())
