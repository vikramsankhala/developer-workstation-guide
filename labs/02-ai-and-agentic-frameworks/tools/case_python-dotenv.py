from dotenv import load_dotenv
import os
open("demo.env","w").write("GEMINI_MODEL=set-me\n")
load_dotenv("demo.env")
print(os.environ["GEMINI_MODEL"])
