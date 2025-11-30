# Isso é apenas um teste, não sendo necessario carregar o .env com o `uv run --env-file='.env'`
#
# Ou pode definir o arquivo __init__.py pasta src/examples/ex001 e carregar o .env lá com `python-dotenv`

import os

from dotenv import load_dotenv

load_dotenv()

print(f"{os.getenv('OPENAI_API_KEY')=}")
print(f"{os.getenv('GOOGLE_API_KEY')=}")
