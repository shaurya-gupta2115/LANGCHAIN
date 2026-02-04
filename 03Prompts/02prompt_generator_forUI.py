from langchain_core.prompts import PromptTemplate

template = PromptTemplate(
    template="""
        Please summarize the research paper titled "{paper_input}" with the following specifications:
        Explanation Style: {style_input}  
        Explanation Length: {character_input_length}  
    """,
    input_variables=["paper_input", "style_input", "character_input_length"],
    validate_template = True # template me jo bhi varaibles use ho rhe hai wo input_variables me hone chahiye , ye check krne ka   kaam krta hai    
)

template.save("03Prompts/research_assistant_geminiPrompt.json")