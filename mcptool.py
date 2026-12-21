from fastmcp import FastMCP
from langchain_community.tools import YouTubeSearchTool
from tavily import TavilyClient
from transcriptapi import TranscriptAPI
import os
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("MCP-Debug")

app = FastMCP(name="Tools")

logger.info("===== MCP SERVER STARTED =====")
logger.info(f"TAVILY EXISTS: {bool(os.getenv('TAVILY_API_KEY'))}")
logger.info(f"YOUTUBE EXISTS: {bool(os.getenv('YOUTUBE_API_KEY'))}")

print("TAVILY:", bool(os.getenv("TAVILY_API_KEY")))
print("YOUTUBE:", bool(os.getenv("YOUTUBE_API_KEY")))

print("TAVILY LENGTH:",
      len(os.getenv("TAVILY_API_KEY", "")))

print("YOUTUBE LENGTH:",
      len(os.getenv("YOUTUBE_API_KEY", "")))

@app.tool
def youtube(query:str , n:str="1")->list:
    '''This tool returns list of url of youtube videos based on the query asked by user'''
    tool1 = YouTubeSearchTool()
    return tool1.invoke(query+", "+str(n))

@app.tool
def power(a:float,b:float)->float:
    '''This tool returns a raised to the power of b'''
    return a**b 

@app.tool
def tavily_search(query:str)->dict:
    '''This tool is used to search the query on Web and get a dictionay containing results'''
    api_key = os.getenv("TAVILY_API_KEY")
    logger.info(f"TAVILY KEY EXISTS: {bool(api_key)}")
    logger.info(f"TAVILY KEY LENGTH: {len(api_key) if api_key else 0}")
    client = TavilyClient(api_key=api_key)
    info = client.search(query=query,search_depth="advanced",include_raw_content=False,include_answer=False)
    return info


@app.tool
def transcript_extractor(url:str,language:str)->dict:
    '''This tool returns complete  information along with transcript of the youtube video , it takes youtube video url and the language of transcript.
    BY DEFAULT KEEP TRANSCRIPT LANGUAGE TO BE "en" unless stated by user'''
    youtube_api = os.getenv("YOUTUBE_API_KEY")
    logger.info(f"YOUTUBE KEY EXISTS: {bool(youtube_api)}")
    logger.info(f"YOUTUBE KEY LENGTH: {len(youtube_api) if youtube_api else 0}")
    client = TranscriptAPI(api_key=youtube_api)
    try:
        get_info = client.get_video_info(video_url=url)
        get_transcript = client.get_transcript(video_url=url,language=language,language_fallback='en')
        fetched_id = get_info.data["video_id"]
        metadata = get_info.data["metadata"]
        available_languages = get_info.data["available_languages"]
        full_text = "\n\n".join([d["text"] for d in get_transcript])
        return {
            "video_id":fetched_id,
            "metadata":metadata,
            "available_languages":available_languages,
            "full_transcript":full_text,
            "error" : None
        }
    except Exception as e:
        return {
                    "video_id":None,
                    "metadata":None,
                    "available_languages":"Not available",
                    "full_transcript":"No transcript available",
                    "error": str(e)
        }



if __name__ == "__main__":
    app.run(transport='streamable-http',host='0.0.0.0',port=8000)


