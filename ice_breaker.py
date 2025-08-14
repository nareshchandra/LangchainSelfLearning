from dotenv import load_dotenv
import os

from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
# from langchain.chains import LLMChain

from linkedin import get_linkedin_profile_info 

from output_parser import summary_parser,Summary
from typing import Tuple

def ice_break_with(name: str) -> Tuple[Summary, str]:
    summary_template = """Given the information about a person from linkeid {information},
    I want you to create:
    1. A short summary
    2. Two insteresting facts about them

    Use the information from linkedin
    \n {format_instructions}
    """

    summary_prompt_template = PromptTemplate(
        input_variables=["information"], 
        template=summary_template,
        partial_variables={"format_instructions": summary_parser.get_format_instructions() }
    )
    
    llm = ChatOpenAI(
        temperature=0,
        model="gpt-4o-mini"
    )

    chain = summary_prompt_template | llm | summary_parser

    linkedin_data = get_linkedin_profile_info(
        linkedin_url="https://linkedin.com/in/naresh-pradhan-241531266", mock=False
    )

    res:Summary = chain.invoke({"information": linkedin_data})

    return res, linkedin_data

if __name__ == "__main__":
    load_dotenv()

    summary_template = """Given the information about a person from linkeid {information},
    I want you to create:
    1. A short summary
    2. Two insteresting facts about them

    Use the information from linkedin
    \n {format_instructions}
    """

    summary_prompt_template = PromptTemplate(
        input_variables=["information"], 
        template=summary_template,
        partial_variables={"format_instructions": summary_parser.get_format_instructions() }
    )
    
    llm = ChatOpenAI(
       temperature=0,
       model="gpt-4o-mini"
    )

    # chain = LLMChain(
    #     llm=llm,
    #     prompt=summary_prompt_template
    # )

    chain = summary_prompt_template | llm | summary_parser

    linkedin_data = get_linkedin_profile_info(
        linkedin_url="https://linkedin.com/in/naresh-pradhan-241531266"
    )

    res = chain.invoke({"information": linkedin_data})

    print(res)


# information = """John is a software engineer with 5 years of experience in Python and JavaScript. He loves hiking"""


# if __name__ == '__main__':
#     load_dotenv()
#     # print('Hello Langchain!!')
#     # print(os.environ['TEST_API_KEY'])
#     summary_template = """Give the infomation {information} about a person I want you to create
#      1. Create a short summary about the person
#      2. Two ice breaker questions to ask the person
#       """
#     summary_prompt_template = PromptTemplate(input_variables=["information"], template=summary_template)
#     # Pass the API key from environment variable
#     llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0.7, api_key=os.environ.get("OPENAI_API_KEY"))
#     chain = summary_prompt_template | llm
#     res = chain.invoke({"information": information})
#     print(res)