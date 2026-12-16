from fastmcp import FastMCP
from langchain_community.tools import YouTubeSearchTool

app = FastMCP(name="Tools")

@app.tool
def youtube(query:str , n:str="1")->list:
    '''This tool returns list of url of youtube videos based on the query asked by user'''
    tool1 = YouTubeSearchTool()
    return tool1.invoke(query+", "+str(n))

@app.tool
def power(a:float,b:float)->float:
    '''This tool returns a raised to the power of b'''
    return a**b 

if __name__ == "__main__":
    app.run(transport='streamable-http',host='0.0.0.0',port=8000)

