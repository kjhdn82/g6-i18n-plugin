"""다국어(i18n) 플러그인"""
__all__ = ["admin", "user"]

from .admin import register_admin_menu, register_admin_router
from .user import register_user_router


def register_plugin():
    """플러그인 활성화시 실행"""
    # 데이터베이스 테이블 생성
    from core.database import DBConnect
    from core.models import Base
    from .models import Translation, I18nConfig
    from .plugin_config import DEFAULT_TRANSLATIONS, SUPPORTED_LANGUAGES
    
    try:
        Base.metadata.create_all(
            bind=DBConnect().engine,
            tables=[
                Translation.__table__,
                I18nConfig.__table__
            ],
            checkfirst=True
        )
        print("✅ i18n tables created successfully")
        
        # 기본 설정 및 번역 데이터 생성
        _create_default_config()
        _create_default_translations()
        
    except Exception as e:
        print(f"❌ i18n Table Creation Error: {e}")
    
    # 라우터 등록
    register_admin_router()
    register_user_router()


def _create_default_config():
    """기본 다국어 설정 생성"""
    from core.database import DBConnect
    from .models import I18nConfig
    import json
    
    try:
        with DBConnect().sessionLocal() as db:
            if db.query(I18nConfig).count() > 0:
                return
            
            config = I18nConfig(
                default_language="ko",
                enabled_languages=json.dumps(["ko", "en", "ja"]),
                auto_detect=True,
                show_language_switcher=True
            )
            
            db.add(config)
            db.commit()
            print("✅ Default i18n config created")
            
    except Exception as e:
        print(f"❌ Default i18n config error: {e}")


def _create_default_translations():
    """기본 번역 데이터 생성"""
    from core.database import DBConnect
    from .models import Translation
    from .plugin_config import DEFAULT_TRANSLATIONS
    
    try:
        with DBConnect().sessionLocal() as db:
            if db.query(Translation).count() > 0:
                return
            
            translations = []
            for lang_code, trans_dict in DEFAULT_TRANSLATIONS.items():
                for key, value in trans_dict.items():
                    translations.append(
                        Translation(
                            tr_key=key,
                            language=lang_code,
                            tr_value=value,
                            category="general"
                        )
                    )
            
            db.add_all(translations)
            db.commit()
            print(f"✅ Default translations created ({len(translations)} items)")
            
    except Exception as e:
        print(f"❌ Default translations error: {e}")


def unregister_plugin():
    """플러그인 비활성화시 실행"""
    pass
