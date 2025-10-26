"""다국어 플러그인 데이터베이스 모델"""
from datetime import datetime
from sqlalchemy import Column, Integer, String, Boolean, DateTime, Text
from core.database import DBConnect
from core.models import Base


class Translation(Base):
    """번역 데이터 테이블"""
    __tablename__ = DBConnect().table_prefix + "translation"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    tr_key = Column(String(100), nullable=False, index=True)  # 번역 키 (예: "login", "home")
    language = Column(String(10), nullable=False, index=True)  # 언어 코드 (ko, en, ja)
    tr_value = Column(Text, nullable=False)  # 번역된 텍스트
    category = Column(String(50), default="general")  # 카테고리 (general, menu, error 등)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)


class I18nConfig(Base):
    """다국어 설정 테이블"""
    __tablename__ = DBConnect().table_prefix + "i18n_config"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    default_language = Column(String(10), nullable=False, default="ko")  # 기본 언어
    enabled_languages = Column(Text)  # 활성화된 언어들 (JSON: ["ko", "en", "ja"])
    auto_detect = Column(Boolean, default=True)  # 브라우저 언어 자동 감지
    show_language_switcher = Column(Boolean, default=True)  # 언어 전환 UI 표시
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)

