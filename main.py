# This is a sample Python script.

# Press ⌃R to execute it or replace it with your code.
# Press Double ⇧ to search everywhere for classes, files, tool windows, actions, and settings.


def print_hi(name):
    # Use a breakpoint in the code line below to debug your script.
    print(f'Hi, {name}')  # Press ⌘F8 to toggle the breakpoint.


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    print_hi('PyCharm')

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
import os

# os.environ["LANGSMITH_TRACING"] = "true"
# os.environ["LANGSMITH_API_KEY"] = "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"
# os.environ["LANGSMITH_PROJECT"] = "claim-management"
# os.environ["LANGSMITH_ENDPOINT"] = "https://api.smith.langchain.com"
print(os.getenv("LANGSMITH_API_KEY"))
print(os.getenv("OPENAI_API_KEY"))