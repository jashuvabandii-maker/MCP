


import json
import gradio as gr
from textblob import TextBlob

def sentiment_analysis(text: str) -> str:
    """
    Analyze the sentiment of the given text.

    Args:
        text (str): The text to analyze

    Returns:
        str: A JSON string containing polarity, subjectivity, and assessment
    """
    blob = TextBlob(text)
    sentiment = blob.sentiment
    
    result = {
        "polarity": round(sentiment.polarity, 2),  # -1 (negative) to 1 (positive)
        "subjectivity": round(sentiment.subjectivity, 2),  # 0 (objective) to 1 (subjective)
        "assessment": "positive" if sentiment.polarity > 0 else "negative" if sentiment.polarity < 0 else "neutral"
    }

    return json.dumps(result)

# Create the Gradio interface
demo = gr.Interface(
    fn=sentiment_analysis,
    inputs=gr.Textbox(placeholder="Enter text to analyze..."),
    outputs=gr.Textbox(),  # Changed from gr.JSON() to gr.Textbox()
    title="Text Sentiment Analysis",
    description="Analyze the sentiment of text using TextBlob"
)

# Launch the interface and MCP server
if __name__ == "__main__":
    demo.launch(mcp_server=True)















# import gradio as gr

# def letter_counter(word: str, letter: str) -> int:
#     """
#     Count the number of occurrences of a letter in a word or text.

#     Args:
#         word (str): The input text to search through
#         letter (str): The letter to search for

#     Returns:
#         int: The number of times the letter appears in the text
#     """
#     word = word.lower()
#     letter = letter.lower()
#     count = word.count(letter)
#     return count

# # Create a standard Gradio interface
# demo = gr.Interface(
#     fn=letter_counter,
#     inputs=["textbox", "textbox"],
#     outputs="number",
#     title="Letter Counter",
#     description="Enter text and a letter to count how many times the letter appears in the text."
# )

# # Launch both the Gradio web interface and the MCP server
# if __name__ == "__main__":
#     demo.launch(mcp_server=True)







# from mcp.server.fastmcp import FastMCP

# mcp = FastMCP("Letter Counter Server")

# @mcp.tool()
# def letter_counter(word: str, letter: str) -> int:
#     """
#     Count the number of occurrences of a letter in a text.
#     """
#     word = word.lower()
#     letter = letter.lower()
#     return word.count(letter)

# if __name__ == "__main__":
#     mcp.run()

















# from mcp.server.fastmcp import FastMCP

# # Create an MCP server with a name
# mcp = FastMCP("My First MCP Server")


# @mcp.tool()
# def hello(name: str) -> str:
#     """
#     Simple MCP tool that greets the user.
#     """
#     return f"Hello {name}! This is your MCP server talking."


# @mcp.tool()
# def add(a: int, b: int) -> int:
#     """
#     Add two integers and return the result.
#     """
#     return a + b


# if __name__ == "__main__":
#     # Run the MCP server over stdio (what `mcp dev` expects)
#     mcp.run()



