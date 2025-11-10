from fastapi import FastAPI
from pydantic import BaseModel
from fastapi import FastAPI, UploadFile, File
from presidio_analyzer import AnalyzerEngine
from presidio_anonymizer import AnonymizerEngine
from fastapi.responses import HTMLResponse, PlainTextResponse

app = FastAPI()

class TextInput(BaseModel):
    text: str
    
@app.get("/", response_class=HTMLResponse)
async def home():
    try:
        with open("index.html", "r", encoding="utf-8") as f:
            html_content = f.read()
        return HTMLResponse(content=html_content, status_code=200)
    except FileNotFoundError:
        return HTMLResponse(content="<h1>Erro: Arquivo index.html não encontrado!</h1>", status_code=404)


@app.post("/anonymize")
async def anonymize_document(file: UploadFile = File(...)):
   
    content = await file.read()
    text = content.decode('utf-8')
    
    analyzer = AnalyzerEngine()
    anonymizer = AnonymizerEngine()
    
    results = analyzer.analyze(text=text, language='en')
    
    anonymized_result = anonymizer.anonymize(text=text, analyzer_results=results)
    
    return {
        "original_filename": file.filename,
        "anonymized_text": anonymized_result.text,
        "entities_removed": len(results)
    }

@app.post("/anonymize_text", response_class=PlainTextResponse)
async def anonymize_text(data: TextInput):
    analyzer = AnalyzerEngine()

    results = analyzer.analyze(text=data.text, language='en')
    
    anonymizer = AnonymizerEngine()
    anonymized = anonymizer.anonymize(text=data.text, analyzer_results=results)

    return anonymized.text

