from models.chat_request_model import chatrequestmodel
from config.llm_config import LLMClient
from prompts.sales_ai_prompt import prompt as SALES_SYSTEM_PROMPT
from config.settings import settings
from tools.email_tool import send_email
from tools.search_properties_tool import search_properties

from langchain.agents import create_agent

import json
import pymysql


class chatservice:

    def connect_to_database(self):

        connection = pymysql.connect(
            host=settings.DB_HOST,
            user=settings.DB_USER,
            port=settings.DB_PORT,
            password=settings.DB_PASSWORD,
            database=settings.DB_NAME,
            cursorclass=pymysql.cursors.DictCursor
        )

        return connection

    def ai_chat(self, req: chatrequestmodel):
        #print("inside service class: " + req.user_message)
        # get conversation history
        sql_query = "select * from conv_messages where conv_id=%s"
        connection = self.connect_to_database()
        cursor = connection.cursor()
        cursor.execute(sql_query, (req.conv_id,))
        db_messages = cursor.fetchall()
        conv_history = ""
        messages = []
        for msg in db_messages:
            conv_history = conv_history + f"user_type: {msg["message_from"]} and user_message: {msg["message"]}\n"
            message = { "role": msg["message_from"] , "content": msg["message"] }
            messages.append(message)

        conv_history = conv_history + f"user input: {req.user_message}\n"
        messages.append( { "role": "user", "content": req.user_message } )

        # return conv_history
        llm_client = LLMClient.get_llm_client()
        system_prompt = f"{SALES_SYSTEM_PROMPT}\n{conv_history}"
        # print(prompt)
        
        sales_agent = create_agent(
        model=llm_client,
        system_prompt=system_prompt,
        tools=LLMClient.get_tools())
        agent_result = sales_agent.invoke({"messages": messages})

        raw_response = agent_result["messages"][-1].content

        #print("RAW RESPONSE:", raw_response)

        try:
            ai_response = json.loads(raw_response)
        except json.JSONDecodeError as e:
            print("JSON PARSING ERROR:", e)
            print("INVALID RESPONSE:", raw_response)
            raise ValueError("AI agent did not return valid JSON")

        #print("AI RESPONSE KEYS:", ai_response.keys())

        if "ai_response" not in ai_response:
            raise ValueError(
                f"AI response missing 'ai_response' field. Received: {ai_response}"
            )

        insert_query = "insert into conv_messages(conv_id, message, message_from) values(%s, %s, %s)"
        cursor.execute(insert_query, (req.conv_id, req.user_message, "user" ))

        insert_query = "insert into conv_messages(conv_id, message, message_from) values(%s, %s, %s)"
        cursor.execute(
            insert_query,
            (req.conv_id, ai_response["ai_response"], "assistant")
        )

        connection.commit()
        cursor.close()
        connection.close()
        
        return {
            "ai_response": ai_response
        }