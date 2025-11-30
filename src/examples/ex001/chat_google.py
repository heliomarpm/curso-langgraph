from dotenv import load_dotenv
from rich import print

load_dotenv()


def chat_with_google_genai() -> None:
    # Importando diretamente a classe do modelo Google GenAI
    from langchain_google_genai import ChatGoogleGenerativeAI

    llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")

    print(llm, type(llm))
    print(llm.invoke("Olá, me chamo Heliomar, como vai?"))


def chat_with_init_chat_model() -> None:
    # Outra forma de fazer o mesmo exemplo acima, mas usando o `init_chat_model`
    from langchain.chat_models import init_chat_model

    llm = init_chat_model("google_genai:gemini-2.5-flash")

    print(llm, type(llm))
    print(llm.invoke("Olá, me chamo Heliomar, como vai?"))


if __name__ == "__main__":
    print("[bold green]Usando ChatGoogleGenerativeAI diretamente:[/bold green]")
    chat_with_google_genai()
    print("\n[bold green]Usando init_chat_model para Google GenAI:[/bold green]")
    chat_with_init_chat_model()
