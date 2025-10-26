"""다국어 플러그인 사용자 라우터"""
from fastapi import APIRouter, Request, Response
from fastapi.responses import RedirectResponse

from ..utils import get_current_language, set_language, get_all_translations

router = APIRouter()


@router.get("/change-language/{lang_code}")
async def change_language(request: Request, lang_code: str):
    """언어 변경"""
    # 세션에 언어 저장
    set_language(request, lang_code)
    
    # 쿠키에도 저장 (1년)
    response = RedirectResponse(url=request.headers.get("referer", "/"), status_code=303)
    response.set_cookie(key="language", value=lang_code, max_age=31536000)
    
    return response


@router.get("/translations/{lang_code}")
async def get_translations(lang_code: str):
    """특정 언어의 모든 번역 조회 (API)"""
    translations = get_all_translations(lang_code)
    return {"language": lang_code, "translations": translations}


@router.get("/current-language")
async def current_language(request: Request):
    """현재 언어 조회"""
    lang = get_current_language(request)
    return {"language": lang}
