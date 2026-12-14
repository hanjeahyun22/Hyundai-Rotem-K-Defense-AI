

# Colab에서는 아래처럼 3개 파일로 나눠서 실행하면 구조를 바로 이해하기 좋다.
# 구성은 이렇다.
#   youtube_mcp_server.py   → MCP 서버 파일
#   check_mcp_tools.py      → MCP 도구 목록 확인 파일
#   youtube_agent_client.py → LangChain + GPT 실행 파일

# FastMCP는 mcp.run(transport="http", host=..., port=...) 형태로 HTTP MCP 서버를 실행할 수 있고,
# 기본 MCP 경로는 /mcp/이다.
# LangChain MCP Adapter는 MultiServerMCPClient로 MCP 서버 도구를 가져와 Agent에 연결할 수 있다.

# Colab 전체 실행 순서 정리
#     1. 패키지 설치
#     2. .env 파일 준비
#     3. youtube_mcp_server.py 파일 생성
#     4. MCP 서버 백그라운드 실행
#     5. check_mcp_tools.py 실행해서 도구 목록 확인
#     6. youtube_agent_client.py 실행해서 GPT Agent 실습

# ** 핵심 구조 **
# YouTube URL
#    ↓
# GPT Agent
#    ↓
# MCP Client
#    ↓
# YouTube MCP Server
#    ↓
# get_youtube_transcript_plain 도구 실행
#    ↓
# 스크립트 반환
#    ↓
# GPT가 요약

# 주의 : YouTube 영상에 자막이 없거나, 자막 접근이 제한되어 있으면 스크립트를 가져오지 못할 수 있다.
# 특히 Shorts 영상은 자막이 없는 경우가 많아서, 실습용으로는 자막이 확실히 있는 일반 YouTube 영상을
# 하나 준비해 두는 것이 좋다.

# 1. 패키지 설치
# IPython  !pip install -q fastmcp youtube-transcript-api langchain langchain-openai langchain-mcp-adapters

# Commented out IPython magic to ensure Python compatibility.
# # 참고 - %%writefile : Jupyter Notebook에서 현재 셀의 내용을 파일로 저장하는 명령어
# %%writefile abc.py
# print("Hello World")

# Commented out IPython magic to ensure Python compatibility.
# # MCP 서버 파일 만들기
# %%writefile youtube_mcp_server.py
# from fastmcp import FastMCP
# from youtube_transcript_api import YouTubeTranscriptApi
# from urllib.parse import urlparse, parse_qs
# 
# 
# mcp = FastMCP("YouTube Transcript MCP Server")
# 
# 
# def extract_video_id(youtube_url_or_id: str) -> str:
#     """
#     YouTube URL 또는 video_id에서 video_id만 추출한다.
# 
#     지원 형식:
#     - https://www.youtube.com/watch?v=VIDEO_ID
#     - https://youtu.be/VIDEO_ID
#     - https://www.youtube.com/shorts/VIDEO_ID
#     - VIDEO_ID
#     """
# 
#     text = youtube_url_or_id.strip()
# 
#     # 이미 video_id만 들어온 경우
#     if "youtube.com" not in text and "youtu.be" not in text:
#         return text
# 
#     parsed = urlparse(text)
# 
#     if "youtube.com" in parsed.netloc:
#         query = parse_qs(parsed.query)
# 
#         # 일반 영상 URL
#         if "v" in query:
#             return query["v"][0]
# 
#         # Shorts URL
#         path_parts = parsed.path.strip("/").split("/")
#         if len(path_parts) >= 2 and path_parts[0] == "shorts":
#             return path_parts[1]
# 
#     if "youtu.be" in parsed.netloc:
#         return parsed.path.strip("/").split("/")[0]
# 
#     return ""
# 
# 
# @mcp.tool()
# def get_video_id(youtube_url_or_id: str) -> str:
#     """
#     YouTube URL에서 video_id만 추출해서 반환한다.
#     디버깅용 도구이다.
#     """
#     video_id = extract_video_id(youtube_url_or_id)
# 
#     if not video_id:
#         return "video_id를 추출하지 못했습니다."
# 
#     return video_id
# 
# 
# @mcp.tool()
# def list_youtube_transcripts(youtube_url_or_id: str) -> str:
#     """
#     YouTube 영상에서 사용 가능한 자막 언어 목록을 확인한다.
#     """
# 
#     video_id = extract_video_id(youtube_url_or_id)
# 
#     if not video_id:
#         return "유효한 YouTube 영상 ID를 찾지 못했습니다."
# 
#     try:
#         ytt_api = YouTubeTranscriptApi()
#         transcript_list = ytt_api.list(video_id)
# 
#         lines = []
# 
#         for transcript in transcript_list:
#             lines.append(
#                 f"language={transcript.language}, "
#                 f"language_code={transcript.language_code}, "
#                 f"is_generated={transcript.is_generated}, "
#                 f"is_translatable={transcript.is_translatable}"
#             )
# 
#         if not lines:
#             return "사용 가능한 자막이 없습니다."
# 
#         return "\\n".join(lines)
# 
#     except Exception as e:
#         return f"자막 목록을 가져오지 못했습니다. 원인: {type(e).__name__}: {str(e)}"
# 
# 
# @mcp.tool()
# def get_youtube_transcript(youtube_url_or_id: str, language: str = "ko") -> str:
#     """
#     YouTube 영상 URL 또는 video_id를 입력받아 시간 정보가 포함된 자막 스크립트를 가져온다.
#     language는 기본값이 ko이며, 실패하면 en도 시도한다.
#     """
# 
#     video_id = extract_video_id(youtube_url_or_id)
# 
#     if not video_id:
#         return "유효한 YouTube 영상 ID를 찾지 못했습니다."
# 
#     try:
#         ytt_api = YouTubeTranscriptApi()
# 
#         if language == "ko":
#             transcript = ytt_api.fetch(video_id, languages=["ko", "en"])
#         else:
#             transcript = ytt_api.fetch(video_id, languages=[language, "ko", "en"])
# 
#         lines = []
# 
#         for item in transcript:
#             start = round(item.start, 2)
#             text = item.text.replace("\\n", " ")
#             lines.append(f"[{start}초] {text}")
# 
#         return "\\n".join(lines)
# 
#     except Exception as e:
#         return f"스크립트를 가져오지 못했습니다. 원인: {type(e).__name__}: {str(e)}"
# 
# 
# @mcp.tool()
# def get_youtube_transcript_plain(youtube_url_or_id: str, language: str = "ko") -> str:
#     """
#     YouTube 영상 URL 또는 video_id를 입력받아 시간 정보 없이 스크립트만 가져온다.
#     요약용으로 사용하기 좋다.
#     """
# 
#     video_id = extract_video_id(youtube_url_or_id)
# 
#     if not video_id:
#         return "유효한 YouTube 영상 ID를 찾지 못했습니다."
# 
#     try:
#         ytt_api = YouTubeTranscriptApi()
# 
#         if language == "ko":
#             transcript = ytt_api.fetch(video_id, languages=["ko", "en"])
#         else:
#             transcript = ytt_api.fetch(video_id, languages=[language, "ko", "en"])
# 
#         text_list = [item.text.replace("\\n", " ") for item in transcript]
# 
#         return " ".join(text_list)
# 
#     except Exception as e:
#         return f"스크립트를 가져오지 못했습니다. 원인: {type(e).__name__}: {str(e)}"
# 
# 
# if __name__ == "__main__":
#     mcp.run(
#         transport="http",
#         host="127.0.0.1",
#         port=8000
#     )

# MCP 서버 실행 : 기존에 같은 포트로 서버가 떠 있을 수 있으니 먼저 종료하고 다시 실행
# IPython  !pkill -f youtube_mcp_server.py || true

# IPython  !nohup python youtube_mcp_server.py > youtube_mcp_server.log 2>&1 &

# 로그 확인
# IPython  !sleep 3
# IPython  !cat youtube_mcp_server.log

# Commented out IPython magic to ensure Python compatibility.
# # MCP 도구 확인 파일 만들기 : MCP 서버에서 도구 목록을 가져오는 테스트용
# %%writefile check_mcp_tools.py
# import asyncio
# from langchain_mcp_adapters.client import MultiServerMCPClient
# 
# async def main():
#     client = MultiServerMCPClient(
#         {
#             "youtube": {
#                 "transport": "streamable_http",
#                 "url": "http://127.0.0.1:8000/mcp/",
#             }
#         }
#     )
# 
#     tools = await client.get_tools()
# 
#     print("=== YouTube MCP 서버에서 가져온 도구 목록 ===")
#     for tool in tools:
#         print("-", tool.name)
#         print(" ", tool.description)
# 
# 
# if __name__ == "__main__":
#     asyncio.run(main())
#

# 실행
# IPython  !python check_mcp_tools.py

# Commented out IPython magic to ensure Python compatibility.
# # YouTube MCP 서버에 연결해서, GPT Agent가 유튜브 자막 스크립트를 가져오고
# # 요약하도록 실행하는 파이썬(랭체인)으로 작성된 클라이언트 소스 코드.
# # GPT Agent가 MCP 서버에 접속해서 요약 실행
# 
# # !pip install -q python-dotenv
# 
# %%writefile youtube_agent_client.py
# import os
# import asyncio
# from dotenv import load_dotenv
# from langchain_openai import ChatOpenAI
# from langchain.agents import create_agent
# from langchain_mcp_adapters.client import MultiServerMCPClient
# 
# async def main():
#     load_dotenv()
# 
#     if not os.getenv("OPENAI_API_KEY"):
#         raise ValueError(".env 파일에 OPENAI_API_KEY가 없습니다.")
# 
#     # LangChain이 YouTube MCP 서버에 접속해서 서버가 제공하는 도구 목록을 가져온다.
#     # MCP 서버가 이런 도구를 제공 : @mcp.tool() def get_youtube_transcript_plain(...):...
#     # 그리고 LangChain Client가 MCP 서버에 접속해서 이 도구를 가져온다.
#     # tools = await client.get_tools()
#     # 그다음 GPT Agent에게 연결한다.   agent = create_agent( ...
# 
#     client = MultiServerMCPClient(
#         {
#             "youtube": {
#                 "transport": "streamable_http",
#                 "url": "http://127.0.0.1:8000/mcp/",
#             }
#         }
#     )
# 
#     tools = await client.get_tools()
# 
#     print("=== 연결된 MCP 도구 ===")
#     for tool in tools:
#         print("-", tool.name)
# 
#     llm = ChatOpenAI( model="gpt-4.1-mini",temperature=0 )
# 
#     agent = create_agent(model=llm,tools=tools, system_prompt="""
#         당신은 유튜브 영상 요약 도우미입니다.
# 
#         규칙:
#         1. 사용자가 YouTube URL을 주면 반드시 MCP 도구를 사용해 스크립트를 가져오세요.
#         2. 스크립트 내용을 바탕으로 한국어로 요약하세요.
#         3. 영상에 없는 내용은 임의로 만들어내지 마세요.
#         4. 가능하면 핵심 내용, 주요 개념, 학습 포인트로 나누어 설명하세요.
#         """
#     )
# 
#     youtube_url = "https://www.youtube.com/watch?v=8nt3edWLgIg"   # 타겟 유튜브 주소
# 
#     question = f"""
#         다음 유튜브 영상의 스크립트를 가져와서 교육생이 이해하기 쉽게 요약해줘.
# 
#         URL:
#         {youtube_url}
#         """
# 
#     result = await agent.ainvoke(
#         {
#             "messages": [
#                 {
#                     "role": "user",
#                     "content": question
#                 }
#             ]
#         }
#     )
# 
#     print("\n최종 요약 결과 : ")
#     print(result["messages"][-1].content)
# 
# 
# if __name__ == "__main__":
#     asyncio.run(main())

# 실행
# IPython  !python youtube_agent_client.py