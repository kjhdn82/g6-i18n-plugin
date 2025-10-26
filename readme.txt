Plugin Name: 다국어(i18n) 플러그인
Plugin URI: https://github.com/gnuboard/g6
Maker: G6 Team
Maker URI: https://github.com/gnuboard
Version: 1.0.0
Detail: 한국어, 영어, 일본어 등 다국어를 지원하는 국제화(i18n) 플러그인입니다.
License: MIT License
License URI: https://opensource.org/licenses/MIT

=== 다국어(i18n) 플러그인 ===

[기능]
- 다국어 지원 (한국어, 영어, 일본어, 중국어)
- 언어 전환 UI (헤더 드롭다운)
- 번역 관리 페이지
- 언어팩 가져오기/내보내기 (JSON, CSV)
- 브라우저 언어 자동 감지
- 번역 키-값 관리

[사용 방법]
1. 플러그인 활성화
2. 관리자 메뉴 > 다국어 관리 > 언어 설정
3. 활성화할 언어 선택
4. 번역 관리에서 텍스트 번역 입력

[템플릿 사용법]
{{ _('login') }}  → 로그인 / Login / ログイン
{{ _('home') }}   → 홈 / Home / ホーム

[지원 언어]
- 한국어 (ko)
- English (en)
- 日本語 (ja)
- 中文 (zh)

[관리자 메뉴]
- 번역 관리: /admin/i18n/translations
- 언어 설정: /admin/i18n/config
- 가져오기/내보내기: /admin/i18n/import-export

[버전]
1.0.0

[작성자]
G6 Team


