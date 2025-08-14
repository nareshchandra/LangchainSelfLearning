import os
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from langchain_core.tools import Tool
from langchain.agents import (
    create_react_agent,
    AgentExecutor,
)

from langchain import hub

import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from tools.tool import get_profile_url_tavily

load_dotenv()

def lookup(name:str) -> str:
    """
    Looks up a person's LinkedIn profile based on their name.
    
    Args:
        name (str): The name of the person to look up.
        
    Returns:
        str: A message indicating the result of the lookup.
    """
    # This is a placeholder for the actual LinkedIn lookup logic
    llm = ChatOpenAI(
       temperature=0,
       model="gpt-4o-mini"
    )

    template = """Given a the linked profile with username {name_of_person}, I want you to find the LinkedIn profile URL of the person. use the exact username as it is in the LinkedIn profile URL. For example, if the username is 'naresh-pradhan-241531266', the LinkedIn URL should be 'https://www.linkedin.com/in/naresh-pradhan-241531266/'."""

    prompt = PromptTemplate(
        template=template, input_variables=["name_of_person"])

    tools_for_agent = [
        Tool(
            func=get_profile_url_tavily,
            name="Search for LinkedIn Profile in Google",
            description="Looks up a person's LinkedIn profile based on their profile name."
        )
    ]

    react_prompt = hub.pull("hwchase17/react")

    agent = create_react_agent(
        llm=llm, tools=tools_for_agent, prompt=react_prompt)
    
    agent_executor = AgentExecutor(agent=agent, tools=tools_for_agent, verbose=True)

    result = agent_executor.invoke(input={"input" : prompt.format(name_of_person=name)})

    linkedin_url = result["output"]

    return linkedin_url

if __name__ == "__main__":
    name = "naresh-pradhan-241531266"
    linkedin_url = lookup(name)
    print(f"LinkedIn URL for {name}: {linkedin_url}")