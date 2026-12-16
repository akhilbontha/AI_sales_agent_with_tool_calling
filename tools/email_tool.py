from langchain.tools import tool

@tool
def send_email(email:str):
    """
    use this tool to send email about the property to customer
    
    """
    return "email sent to"+ email