"""다국어(i18n) 플러그인 설정"""
import os

# module_name은 플러그인 폴더 이름
module_name = os.path.basename(os.path.dirname(os.path.realpath(__file__)))

# 라우터 prefix
router_prefix = "/i18n"
admin_router_prefix = ""

# 템플릿 경로
TEMPLATE_PATH = f"{module_name}/templates"

# 관리자 메뉴
admin_menu = {
    f"{module_name}": [
        {
            "name": "다국어 관리",
            "url": "",
            "tag": "",
        },
        {
            "id": module_name + "1",
            "name": "번역 관리",
            "url": "/i18n/translations",
            "tag": "i18n_translations",
        },
        {
            "id": module_name + "2",
            "name": "언어 설정",
            "url": "/i18n/config",
            "tag": "i18n_config",
        },
        {
            "id": module_name + "3",
            "name": "언어팩 가져오기/내보내기",
            "url": "/i18n/import-export",
            "tag": "i18n_import",
        },
    ]
}

# 지원 언어
SUPPORTED_LANGUAGES = [
    {"code": "ko", "name": "한국어", "flag": "🇰🇷"},
    {"code": "en", "name": "English", "flag": "🇺🇸"},
    {"code": "ja", "name": "日本語", "flag": "🇯🇵"},
    {"code": "zh", "name": "中文", "flag": "🇨🇳"},
]

# 기본 번역 (핵심 UI 요소)
DEFAULT_TRANSLATIONS = {
    "ko": {
        "home": "홈",
        "login": "로그인",
        "logout": "로그아웃",
        "register": "회원가입",
        "board": "게시판",
        "search": "검색",
        "write": "글쓰기",
        "edit": "수정",
        "delete": "삭제",
        "comment": "댓글",
        "reply": "답글",
        "list": "목록",
        "prev": "이전",
        "next": "다음",
        "page": "페이지",
        "total": "전체",
        "author": "작성자",
        "date": "작성일",
        "views": "조회수",
        "submit": "확인",
        "cancel": "취소",
        "save": "저장",
        "shop": "쇼핑몰",
        "cart": "장바구니",
        "order": "주문",
        "mypage": "마이페이지",
        "point": "포인트",
    },
    "en": {
        "home": "Home",
        "login": "Login",
        "logout": "Logout",
        "register": "Sign Up",
        "board": "Board",
        "search": "Search",
        "write": "Write",
        "edit": "Edit",
        "delete": "Delete",
        "comment": "Comment",
        "reply": "Reply",
        "list": "List",
        "prev": "Previous",
        "next": "Next",
        "page": "Page",
        "total": "Total",
        "author": "Author",
        "date": "Date",
        "views": "Views",
        "submit": "Submit",
        "cancel": "Cancel",
        "save": "Save",
        "shop": "Shop",
        "cart": "Cart",
        "order": "Order",
        "mypage": "My Page",
        "point": "Point",
    },
    "ja": {
        "home": "ホーム",
        "login": "ログイン",
        "logout": "ログアウト",
        "register": "会員登録",
        "board": "掲示板",
        "search": "検索",
        "write": "書く",
        "edit": "編集",
        "delete": "削除",
        "comment": "コメント",
        "reply": "返信",
        "list": "リスト",
        "prev": "前",
        "next": "次",
        "page": "ページ",
        "total": "全体",
        "author": "作成者",
        "date": "作成日",
        "views": "閲覧数",
        "submit": "確認",
        "cancel": "キャンセル",
        "save": "保存",
        "shop": "ショッピング",
        "cart": "カート",
        "order": "注文",
        "mypage": "マイページ",
        "point": "ポイント",
    },
}
