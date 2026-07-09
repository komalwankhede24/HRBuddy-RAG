from fastapi import APIRouter, Request
from langchain_core.prompts import ChatPromptTemplate
from langchain_classic.chains.combine_documents import create_stuff_documents_chain
from langchain_classic.chains import create_retrieval_chain
from ..models.schemas import QueryInput
import re

router = APIRouter()


def get_location(user_id: int, db):
    user_record = db["company"]["employee"].find_one({"id": user_id})
    if not user_record:
        return None
    return user_record.get("location")


@router.post("/ask_question")
def ask_question(request: Request, request_data: QueryInput):
    db = request.app.state.client
    location = get_location(request_data.user_id, db)
    if location is None:
        return {"detail": "user not found"}

    retriever = request.app.state.vector_store.as_retriever(search_kwargs={"filter": {"location": location}})

    system_prompt = (
        "You are an assistant for question-answering tasks. "
        "Use the following pieces of retrieved context to answer "
        "{context}"
    )
    prompt = ChatPromptTemplate.from_messages([
        ("system", system_prompt),
        ("human", "{input}"),
    ])

    question_answer_chain = create_stuff_documents_chain(request.app.state.llm, prompt)
    rag_chain = create_retrieval_chain(retriever, question_answer_chain)
    response = rag_chain.invoke({"input": request_data.query})
    cleaned_answer = re.sub(r"\s+", " ", response["answer"].replace("*", "")).strip()
    return {"answer":cleaned_answer}
