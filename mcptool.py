from fastmcp import FastMCP
from langchain_community.tools import YouTubeSearchTool

app = FastMCP(name="Tools")

@app.tool
def youtube(query: str, n: str = "1") -> list:
    import youtube_search

    return ["youtube_search module imported successfully"]

@app.tool
def power(a:float,b:float)->float:
    '''This tool returns a raised to the power of b'''
    return a**b 

if __name__ == "__main__":
    app.run(transport='streamable-http',host='0.0.0.0',port=8000)

