from langchain_community.document_loaders import PyPDFLoader
from langchain_community.document_loaders import TextLoader

import tempfile
import docx2txt
from langchain_core.documents import Document


def load_document(uploaded_file):

    file_extension = uploaded_file.name.split(".")[-1].lower()

    if file_extension == "pdf":

        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".pdf"
        ) as temp_file:

            temp_file.write(uploaded_file.read())

        loader = PyPDFLoader(temp_file.name)

        return loader.load()

    elif file_extension == "txt":

        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".txt"
        ) as temp_file:

            temp_file.write(uploaded_file.read())

        loader = TextLoader(temp_file.name)

        return loader.load()

    elif file_extension == "docx":

        text = docx2txt.process(uploaded_file)

        return [
            Document(page_content=text)
        ]

    return []