"""다국어 유틸리티 함수"""
from typing import Optional
from core.database import DBConnect
from .models import Translation, I18nConfig
import json


def get_translation(key: str, language: str = "ko") -> str:
    """번역 텍스트 가져오기"""
    try:
        with DBConnect().sessionLocal() as db:
            translation = db.query(Translation).filter(
                Translation.tr_key == key,
                Translation.language == language,
                Translation.is_active == True
            ).first()
            
            if translation:
                return translation.tr_value
            
            # 번역이 없으면 키 그대로 반환
            return key
            
    except Exception as e:
        print(f"Translation Error: {e}")
        return key


def get_all_translations(language: str = "ko") -> dict:
    """특정 언어의 모든 번역 가져오기"""
    try:
        with DBConnect().sessionLocal() as db:
            translations = db.query(Translation).filter(
                Translation.language == language,
                Translation.is_active == True
            ).all()
            
            return {t.tr_key: t.tr_value for t in translations}
            
    except Exception as e:
        print(f"Get All Translations Error: {e}")
        return {}


def get_current_language(request) -> str:
    """현재 선택된 언어 가져오기"""
    # 세션에서 언어 가져오기
    lang = request.session.get("language")
    if lang:
        return lang
    
    # 쿠키에서 언어 가져오기
    lang = request.cookies.get("language")
    if lang:
        return lang
    
    # 브라우저 언어 자동 감지
    try:
        with DBConnect().sessionLocal() as db:
            config = db.query(I18nConfig).first()
            
            if config and config.auto_detect:
                accept_language = request.headers.get("accept-language", "")
                if accept_language:
                    # 첫 번째 언어 추출
                    first_lang = accept_language.split(",")[0].split("-")[0].lower()
                    
                    enabled_languages = json.loads(config.enabled_languages)
                    if first_lang in enabled_languages:
                        return first_lang
            
            # 기본 언어 반환
            return config.default_language if config else "ko"
            
    except Exception:
        return "ko"


def set_language(request, language: str):
    """언어 설정"""
    request.session["language"] = language

