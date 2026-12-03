from importlib import metadata

LIBRARIES = ["requests", "httpx", "python-dotenv"]

for name in LIBRARIES:
    print(name, metadata.version(name))
