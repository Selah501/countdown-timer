# 501Timer - Countdown Timer

2025년 10월, 영상을 보며 Claude Code로 만든 **첫 앱**입니다. 여기에서 시작해 지금은 [작은 사업을 AI와 함께 운영](https://github.com/Selah501)하고 있습니다. 배운 흔적으로 처음 모습 그대로 둡니다.

`index.html`을 브라우저로 열면 바로 쓸 수 있습니다.

## 📁 파일 구조

### 🚀 **배포용 파일**
- `index.html` - **메인 파일** (모든 CSS/JS 포함된 완전한 단일 파일)
- `netlify-deploy-standalone.zip` - **Netlify 업로드용 ZIP 파일**

### 📚 **참조용 폴더** (배포 시 필요 없음)
- `css/style.css` - 원본 CSS 파일 (참조용)
- `js/countdown.js` - 원본 JavaScript 파일 (참조용)

## 🛠️ **배포 방법**

1. **Netlify 업로드**: `netlify-deploy-standalone.zip` 파일을 드래그&드롭
2. **개별 파일 업로드**: `index.html` 파일만 업로드

## ✅ **해결된 문제**

- ❌ **문제**: CSS가 로드되지 않아 디자인 없이 텍스트만 표시
- ✅ **해결**: CSS와 JavaScript를 HTML에 직접 임베드하여 외부 파일 의존성 제거
- ✅ **결과**: 단일 HTML 파일로 모든 기능과 디자인 완벽 작동

## 🎯 **특징**

- 애드센스 코드 포함
- 완전한 반응형 디자인
- 다크/라이트 테마 지원
- 키보드 단축키 지원
- PWA 기능 지원
- 알림 및 사운드 지원