"""다국어 플러그인 관리자 라우터"""
from fastapi import APIRouter, Request, Form, Depends
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session
import json

from core.database import get_db
from core.template import AdminTemplates
from ..models import Translation, I18nConfig
from ..plugin_config import TEMPLATE_PATH, admin_router_prefix, module_name, SUPPORTED_LANGUAGES

admin_router = APIRouter(prefix=admin_router_prefix, tags=[module_name + '_admin'])
templates = AdminTemplates()


@admin_router.get("/i18n/config")
async def i18n_config_form(request: Request, db: Session = Depends(get_db)):
    """언어 설정 페이지"""
    request.session["menu_key"] = module_name
    request.session["plugin_submenu_key"] = module_name + "2"
    
    config = db.query(I18nConfig).first()
    
    if not config:
        config = I18nConfig(
            default_language="ko",
            enabled_languages=json.dumps(["ko", "en"]),
            auto_detect=True,
            show_language_switcher=True
        )
        db.add(config)
        db.commit()
        db.refresh(config)
    
    enabled_langs = json.loads(config.enabled_languages) if config.enabled_languages else []
    
    return templates.TemplateResponse(
        f"{TEMPLATE_PATH}/admin/config.html",
        {
            "request": request,
            "config": config,
            "enabled_langs": enabled_langs,
            "supported_languages": SUPPORTED_LANGUAGES,
        }
    )


@admin_router.post("/i18n/config")
async def i18n_config_update(
    request: Request,
    default_language: str = Form("ko"),
    auto_detect: bool = Form(False),
    show_language_switcher: bool = Form(False),
    db: Session = Depends(get_db)
):
    """언어 설정 저장"""
    config = db.query(I18nConfig).first()
    
    if not config:
        config = I18nConfig()
        db.add(config)
    
    # 활성화된 언어들 수집
    form_data = await request.form()
    enabled_languages = []
    for key in form_data:
        if key.startswith("lang_"):
            lang_code = key.replace("lang_", "")
            enabled_languages.append(lang_code)
    
    config.default_language = default_language
    config.enabled_languages = json.dumps(enabled_languages)
    config.auto_detect = auto_detect
    config.show_language_switcher = show_language_switcher
    
    db.commit()
    
    return RedirectResponse(url="/admin/i18n/config?saved=1", status_code=303)


@admin_router.get("/i18n/translations")
async def i18n_translations_list(request: Request, db: Session = Depends(get_db)):
    """번역 관리 페이지"""
    request.session["menu_key"] = module_name
    request.session["plugin_submenu_key"] = module_name + "1"
    
    # 모든 번역 키 가져오기
    all_keys = db.query(Translation.tr_key).distinct().all()
    keys = [k[0] for k in all_keys]
    
    # 각 키별로 모든 언어의 번역 가져오기
    translations_by_key = {}
    for key in keys:
        translations = db.query(Translation).filter(Translation.tr_key == key).all()
        translations_by_key[key] = {t.language: t.tr_value for t in translations}
    
    return templates.TemplateResponse(
        f"{TEMPLATE_PATH}/admin/translations.html",
        {
            "request": request,
            "translations": translations_by_key,
            "languages": SUPPORTED_LANGUAGES,
        }
    )


@admin_router.post("/i18n/translations/update")
async def i18n_translations_update(request: Request, db: Session = Depends(get_db)):
    """번역 업데이트"""
    form_data = await request.form()
    
    for key, value in form_data.items():
        if key.startswith("tr_"):
            # tr_{key}_{language} 형식
            parts = key.split("_", 2)
            if len(parts) == 3:
                tr_key = parts[1]
                language = parts[2]
                
                # 번역 찾기 또는 생성
                translation = db.query(Translation).filter(
                    Translation.tr_key == tr_key,
                    Translation.language == language
                ).first()
                
                if translation:
                    translation.tr_value = value
                else:
                    translation = Translation(
                        tr_key=tr_key,
                        language=language,
                        tr_value=value
                    )
                    db.add(translation)
    
    db.commit()
    
    return RedirectResponse(url="/admin/i18n/translations?saved=1", status_code=303)


@admin_router.get("/i18n/import-export")
async def i18n_import_export(request: Request, db: Session = Depends(get_db)):
    """언어팩 가져오기/내보내기 페이지"""
    request.session["menu_key"] = module_name
    request.session["plugin_submenu_key"] = module_name + "3"
    
    # 번역 통계
    translation_count = {}
    for lang in SUPPORTED_LANGUAGES:
        count = db.query(Translation).filter(Translation.language == lang["code"]).count()
        translation_count[lang["code"]] = count
    
    return templates.TemplateResponse(
        f"{TEMPLATE_PATH}/admin/import-export.html",
        {
            "request": request,
            "translation_count": translation_count,
            "languages": SUPPORTED_LANGUAGES,
        }
    )


@admin_router.get("/i18n/export/{lang_code}")
async def export_translations(lang_code: str, db: Session = Depends(get_db)):
    """번역 데이터 내보내기 (JSON)"""
    translations = db.query(Translation).filter(Translation.language == lang_code).all()
    
    export_data = {
        "language": lang_code,
        "count": len(translations),
        "translations": [
            {
                "key": t.tr_key,
                "value": t.tr_value,
                "category": t.category
            }
            for t in translations
        ]
    }
    
    from fastapi.responses import JSONResponse
    return JSONResponse(
        content=export_data,
        headers={
            "Content-Disposition": f"attachment; filename=translations_{lang_code}.json"
        }
    )


@admin_router.post("/i18n/import")
async def import_translations(
    request: Request,
    language: str = Form(...),
    db: Session = Depends(get_db)
):
    """번역 데이터 가져오기 (JSON)"""
    # 파일 업로드 처리는 추후 구현
    # 현재는 기본 번역 재생성
    from ..plugin_config import DEFAULT_TRANSLATIONS
    
    if language in DEFAULT_TRANSLATIONS:
        trans_dict = DEFAULT_TRANSLATIONS[language]
        
        for key, value in trans_dict.items():
            translation = db.query(Translation).filter(
                Translation.tr_key == key,
                Translation.language == language
            ).first()
            
            if not translation:
                translation = Translation(
                    tr_key=key,
                    language=language,
                    tr_value=value
                )
                db.add(translation)
        
        db.commit()
    
    return RedirectResponse(url="/admin/i18n/import-export?imported=1", status_code=303)
