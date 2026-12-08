from fastapi import APIRouter
router = APIRouter() # 라우터 객체 
# 서비스 메소드 가져오기 
from Service import ingest_doc

# 1) 원문 -> 벡터 저장 REST
@router.post("/ingest")
async def ingest( body: dict ):
    return ingest_doc( body['contents'] )
