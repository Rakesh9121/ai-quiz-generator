import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from models import QuizOutput # Import our Pydantic schema

# Load API key from .env file
load_dotenv()

def get_quiz_generation_chain():

    parser = JsonOutputParser(pydantic_object=QuizOutput)

    model = ChatGoogleGenerativeAI(model="gemini-2.5-flash", 
                                   temperature=0.7,
                                   google_api_key=os.getenv("GEMINI_API_KEY"))

    prompt_template = """
    You are an expert quiz creator. Your task is to generate a complete quiz 
    from the provided Wikipedia article text.
    
    The quiz must be structured as a JSON object that strictly adheres 
    to the provided format instructions.
    
    ARTICLE_TEXT:
    {article_text}
    
    FORMAT_INSTRUCTIONS:
    {format_instructions}
    """

    prompt = ChatPromptTemplate.from_template(
        template=prompt_template,
        partial_variables={"format_instructions": parser.get_format_instructions()}
    )

    # 4. Create the chain
    chain = prompt | model | parser

    return chain