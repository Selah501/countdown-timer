import os
import zipfile

# --- 1. HTML 파일 내용 정의 (가장 최신 index.html 및 필수 3종) ---

# 1. index.html 내용 (가장 최신 타이머 앱 코드)
INDEX_HTML_CONTENT = """
<!DOCTYPE html>
<html lang="ko">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>501Timer - 생산성 타이머</title>
    <!-- Tailwind CSS CDN (필수) -->
    <script src="https://cdn.tailwindcss.com"></script>
    <!-- 애드센스 코드 (필수) -->
    <script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-2693712504195100" crossorigin="anonymous"></script>

    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=swap');
        
        :root {
            --bg-color: #1a1a2e;
            --card-bg: #2b2c49;
            --text-color: #ffffff;
            --primary-color: #7f5af0;
            --accent-color: #ff8906;
            --light-bg: #3c3c62;
        }

        body {
            font-family: 'Inter', sans-serif;
            background-color: var(--bg-color);
            display: flex;
            flex-direction: column;
            align-items: center;
            min-height: 100vh;
            padding-bottom: 6rem;
            color: var(--text-color);
            transition: background-color 0.3s;
        }
        .timer-card {
            background-color: var(--card-bg);
            box-shadow: 0 15px 30px rgba(0, 0, 0, 0.3);
            border-radius: 2rem;
            max-width: 450px;
            width: 90%;
            margin-top: 4rem;
            padding: 2.5rem 1.5rem;
            text-align: center;
            transition: background-color 0.3s, box-shadow 0.3s;
        }
        .timer-display {
            font-size: 5rem;
            font-weight: 800;
            letter-spacing: -3px;
            color: var(--text-color);
            background-color: var(--light-bg);
            border-radius: 1.25rem;
            padding: 0.5rem 0;
            margin-bottom: 1.5rem;
            box-shadow: inset 0 2px 4px rgba(0, 0, 0, 0.2);
            display: flex;
            justify-content: center;
            align-items: center;
        }
        .timer-display span {
            min-width: 80px;
        }
        .input-group input {
            background-color: var(--light-bg);
            border: 1px solid #4a4a6b;
            color: var(--text-color);
            font-size: 1.125rem;
            padding: 0.75rem;
            border-radius: 0.75rem;
            text-align: center;
            transition: border-color 0.3s;
        }
        .input-group input:focus {
            border-color: var(--primary-color);
            outline: none;
        }
        
        /* Control Buttons Styling */
        .control-btn {
            width: 90px;
            height: 90px;
            border-radius: 50%;
            font-weight: 700;
            color: #fff;
            display: flex;
            align-items: center;
            justify-content: center;
            box-shadow: 0 8px 15px rgba(0, 0, 0, 0.3);
            transition: transform 0.1s, box-shadow 0.1s;
        }
        .control-btn:active {
            transform: translateY(2px);
            box-shadow: 0 4px 10px rgba(0, 0, 0, 0.4);
        }

        .start-btn { background-color: #4CAF50; } /* Green */
        .pause-btn { background-color: #FFC107; } /* Amber */
        .reset-btn { background-color: #F44336; } /* Red */

        /* Utility Footer Content Styling */
        .content-section {
            background-color: var(--card-bg);
            color: var(--text-color);
            transition: background-color 0.3s;
        }
        .content-section h2 { color: var(--primary-color); }
        .content-section h3 { color: var(--accent-color); }
        footer a { color: #aaa; transition: color 0.2s; }
        footer a:hover { color: var(--primary-color); }

        /* Mobile Adjustments */
        @media (max-width: 640px) {
            .timer-display { font-size: 4rem; }
            .control-btn { width: 70px; height: 70px; font-size: 0.875rem; }
        }
    </style>
</head>
<body>

    <div class="timer-card">
        <!-- Header & Settings -->
        <div class="flex justify-between items-center mb-6">
            <h1 class="text-3xl font-extrabold text-white tracking-wider">501Timer</h1>
            <div class="flex space-x-3">
                <button id="toggle-dark-mode" class="p-2 rounded-full bg-light-bg hover:bg-opacity-80 transition duration-150">
                    <!-- Moon icon for dark mode toggle -->
                    <svg id="moon-icon" xmlns="http://www.w3.org/2000/svg" class="h-6 w-6 text-yellow-300" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M20.354 15.354A9 9 0 018.646 3.646 9.003 9.003 0 0012 21a9.003 9.003 0 008.354-5.646z" />
                    </svg>
                </button>
                <button class="p-2 rounded-full bg-light-bg hover:bg-opacity-80 transition duration-150">
                    <!-- Settings icon -->
                    <svg xmlns="http://www.w3.org/2000/svg" class="h-6 w-6 text-gray-400" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10.325 4.317c.426-1.756 2.924-1.756 3.35 0a1.724 1.724 0 002.573 1.066c1.543-.94 3.31.826 2.37 2.37a1.724 1.724 0 001.065 2.572c1.756.426 1.756 2.924 0 3.35-.397.772-1.09 1.465-1.066 2.573-.94 1.543.826 3.31 2.37 2.37a1.724 1.724 0 001.065 2.572c1.756.426 1.756 2.924 0 3.35z" />
                    </svg>
                </button>
            </div>
        </div>

        <p class="text-gray-400 mb-6 font-medium tracking-widest uppercase text-sm">Productivity Timer</p>

        <!-- Timer Display -->
        <div class="timer-display">
            <span id="min">00</span><span class="text-gray-400 font-normal">:</span><span id="sec">00</span>
        </div>

        <!-- Custom Input & Set Button -->
        <div class="input-group flex space-x-2 mb-6">
            <input id="input-min" type="number" placeholder="MIN" class="w-1/3 text-center">
            <input id="input-sec" type="number" placeholder="SEC" class="w-1/3 text-center">
            <button id="set-timer" class="w-1/3 bg-primary-color text-white font-semibold py-3 rounded-xl hover:bg-opacity-90 transition duration-150 shadow-md">SET</button>
        </div>

        <!-- Quick Timers -->
        <div class="mt-6 text-center">
            <h3 class="text-lg font-semibold text-gray-300 mb-3">Quick Timers</h3>
            <div class="flex flex-wrap justify-center gap-2">
                <button class="quick-timer-btn bg-light-bg hover:bg-opacity-80 text-white font-medium py-2 px-4 rounded-full text-sm" data-time="3600">60 MIN</button>
                <button class="quick-timer-btn bg-light-bg hover:bg-opacity-80 text-white font-medium py-2 px-4 rounded-full text-sm" data-time="1800">30 MIN</button>
                <button class="quick-timer-btn bg-light-bg hover:bg-opacity-80 text-white font-medium py-2 px-4 rounded-full text-sm" data-time="1500">25 MIN</button>
                <button class="quick-timer-btn bg-light-bg hover:bg-opacity-80 text-white font-medium py-2 px-4 rounded-full text-sm" data-time="900">15 MIN</button>
            </div>
            <div class="flex flex-wrap justify-center gap-2 mt-2">
                <button class="quick-timer-btn bg-light-bg hover:bg-opacity-80 text-white font-medium py-2 px-4 rounded-full text-sm" data-time="300">5 MIN</button>
                <button class="quick-timer-btn bg-light-bg hover:bg-opacity-80 text-white font-medium py-2 px-4 rounded-full text-sm" data-time="60">1 MIN</button>
                <button class="quick-timer-btn bg-light-bg hover:bg-opacity-80 text-white font-medium py-2 px-4 rounded-full text-sm" data-time="30">30 SEC</button>
            </div>
        </div>

        <!-- Control Buttons (Start/Pause/Reset) -->
        <div class="flex justify-center space-x-6 mt-8">
            <button id="start-pause" class="control-btn start-btn">
                <span id="start-pause-text">START</span>
            </button>
            <button id="reset" class="control-btn reset-btn">
                RESET
            </button>
        </div>
        
        <div class="mt-8 text-gray-400 text-sm space-y-2 text-center">
            <p><span class="font-semibold">Keyboard:</span> SPACE = Start/Pause | ESC = Reset</p>
            <p>🔔 Sound & notification alerts when timer completes</p>
            <p>📱 Works perfectly on mobile, tablet, and desktop</p>
        </div>
    </div>
    
    <!-- 애드센스 승인용 콘텐츠 보강 (500단어 이상) -->
    <div class="w-full max-w-4xl px-4 mt-16 text-gray-300">
        <h2 class="text-3xl font-bold text-center text-primary-color mb-6 border-b border-gray-600 pb-2">생산성 극대화 가이드: 포모도로 기법과 집중력 팁</h2>
        
        <div class="content-section p-6 rounded-xl shadow-lg space-y-6">
            <h3 class="text-2xl font-semibold text-accent-color">포모도로 기법이란 무엇인가요?</h3>
            <p>
                포모도로 기법(Pomodoro Technique)은 1980년대 후반 프란체스코 시릴로(Francesco Cirillo)가 개발한 시간 관리 방법론입니다. 이 기법의 핵심은 **25분 집중, 5분 휴식**의 반복을 통해 집중력과 생산성을 극대화하는 것입니다. '포모도로'는 이탈리아어로 토마토를 뜻하는데, 시릴로가 토마토 모양의 주방 타이머를 사용한 데서 이름이 유래되었습니다. 이 단순한 구조는 우리의 뇌가 장시간 집중하는 데 따르는 피로를 줄여주고, 정해진 시간 동안 오직 하나의 작업에만 몰입하도록 강제하여 업무의 효율을 높입니다. 
                집중 시간 동안에는 방해 요소를 완전히 차단하고, 휴식 시간에는 자리에서 일어나 몸을 움직이거나 눈을 쉬게 해주는 것이 중요합니다. 이 기법은 특히 멀티태스킹의 유혹에서 벗어나고 싶은 분들과, 긴 마감 기한을 가진 프로젝트를 체계적으로 관리해야 하는 분들에게 매우 효과적입니다. 저희 501Timer는 이 포모도로 기법을 완벽하게 지원하도록 설계되었습니다.
            </p>

            <h3 class="text-2xl font-semibold text-accent-color">AI 시대에 생산성이 중요한 이유</h3>
            <p>
                인공지능(AI)이 일상 업무를 빠르게 대체하고 있는 현 시대에, 인간의 역할은 AI가 할 수 없는 **창의적 사고, 문제 해결, 그리고 복잡한 판단**에 집중되고 있습니다. 이러한 고차원적 사고는 깊은 집중력이 필수적입니다. 단순히 많은 시간을 일하는 것이 아니라, **'몰입의 질'**이 경쟁력이 되는 시대입니다. 포모도로와 같은 구조화된 시간 관리 기법은 AI가 처리할 수 없는 고부가가치 활동에 우리의 정신 에너지를 온전히 쏟을 수 있도록 돕습니다. 
                특히 60세에 새로운 도전을 시작하는 사용자분들께는 젊은 세대보다 더 효율적인 시간 관리가 성공의 핵심이 될 수 있습니다. 501Timer를 활용하여 집중 시간을 정교하게 관리하고, 남는 시간을 새로운 AI 기술 학습이나 사업 아이디어 구상에 활용하시길 권장합니다.
            </p>

            <h3 class="text-2xl font-semibold text-accent-color">성공적인 집중을 위한 5가지 실용적인 팁</h3>
            <p>
                단순히 타이머를 맞춘다고 해서 집중력이 생기는 것은 아닙니다. 다음 5가지 팁을 통해 포모도로 세션의 효과를 극대화해 보세요.
            </p>
            <ul class="list-disc list-inside space-y-2 ml-4">
                <li>**환경 정리:** 책상 위의 불필요한 물건을 치우고, 디지털 환경(브라우저 탭, 알림)도 정리하여 시각적 방해 요소를 제거하세요.</li>
                <li>**첫 5분의 원칙:** 작업 시작 후 첫 5분이 가장 어렵습니다. 이 5분 동안은 무조건 계획된 작업만 한다는 규칙을 세우세요.</li>
                <li>**휴식의 질:** 5분 휴식 시간에는 스마트폰을 보거나 SNS를 하는 대신, 자리에서 일어나 스트레칭을 하거나 창밖을 보며 눈을 쉬게 해주는 것이 좋습니다.</li>
                <li>**큰 일 쪼개기:** 부담스러운 큰 작업을 포모도로 세션(25분) 단위로 쪼개어 목표를 설정하면 심리적 부담이 줄어듭니다.</li>
                <li>**기록:** 매일 몇 번의 포모도로 세션을 완료했는지 기록하면 성취감을 느끼고 동기 부여에 도움이 됩니다.</li>
            </ul>
            <p class="text-sm text-gray-400 mt-4">
                이 팁들과 함께 501Timer를 사용한다면 사용자님의 생산성은 분명히 새로운 수준으로 향상될 것입니다. 성공적인 AI 앱 개발 목표를 달성하시길 진심으로 응원합니다. 이 페이지의 내용은 애드센스 정책 준수를 위해 제공되는 정보성 콘텐츠입니다.
            </p>
        </div>
    </div>
    <!-- 필수 3종 페이지 링크 (바닥글) 유지 -->
    <footer class="w-full bg-card-bg border-t border-gray-700 mt-12 p-6 shadow-inner text-center text-sm text-gray-500">
        <div class="max-w-4xl mx-auto flex flex-wrap justify-center gap-x-6 gap-y-2">
            <a href="privacy.html" class="text-gray-400 hover:text-primary-color font-medium">개인정보처리방침 (Privacy Policy)</a>
            <span class="text-gray-500">|</span>
            <a href="terms.html" class="text-gray-400 hover:text-primary-color font-medium">이용약관 (Terms of Service)</a>
            <span class="text-gray-500">|</span>
            <a href="contact.html" class="text-gray-400 hover:text-primary-color font-medium">연락처 (Contact)</a>
        </div>
        <p class="mt-3 text-xs">© 2025 501Timer. All Rights Reserved. 개발자: 아산의 60세 AI 앱 개발자</p>
    </footer>

    <script>
        const minDisplay = document.getElementById('min');
        const secDisplay = document.getElementById('sec');
        const inputMin = document.getElementById('input-min');
        const inputSec = document.getElementById('input-sec');
        const setTimerBtn = document.getElementById('set-timer');
        const startPauseBtn = document.getElementById('start-pause');
        const startPauseText = document.getElementById('start-pause-text');
        const resetBtn = document.getElementById('reset');
        const quickTimerBtns = document.querySelectorAll('.quick-timer-btn');
        const toggleDarkModeBtn = document.getElementById('toggle-dark-mode');
        const moonIcon = document.getElementById('moon-icon');

        let totalSeconds = 0;
        let isRunning = false;
        let timerInterval = null;
        let isDarkMode = true;

        const AUDIO_CONTEXT = new (window.AudioContext || window.webkitAudioContext)();
        
        // Timer Logic
        function updateDisplay() {
            const minutes = String(Math.floor(totalSeconds / 60)).padStart(2, '0');
            const seconds = String(totalSeconds % 60).padStart(2, '0');
            minDisplay.textContent = minutes;
            secDisplay.textContent = seconds;
            document.title = totalSeconds > 0 ? `(${minutes}:${seconds}) 501Timer` : '501Timer - 생산성 타이머';
        }

        function setTimer(min, sec) {
            totalSeconds = (parseInt(min) || 0) * 60 + (parseInt(sec) || 0);
            if (totalSeconds < 0) totalSeconds = 0;
            updateDisplay();
            startPauseBtn.disabled = totalSeconds === 0;
            if (totalSeconds === 0) {
                resetTimer();
            }
        }

        function startTimer() {
            if (isRunning || totalSeconds <= 0) return;
            
            isRunning = true;
            startPauseText.textContent = 'PAUSE';
            startPauseBtn.classList.remove('start-btn');
            startPauseBtn.classList.add('pause-btn');
            
            // Notification Permission
            if (Notification.permission === "default") {
                Notification.requestPermission();
            }

            timerInterval = setInterval(() => {
                totalSeconds--;
                updateDisplay();

                if (totalSeconds <= 0) {
                    clearInterval(timerInterval);
                    isRunning = false;
                    startPauseText.textContent = 'START';
                    startPauseBtn.classList.remove('pause-btn');
                    startPauseBtn.classList.add('start-btn');
                    
                    playCompletionSound();
                    sendNotification();
                    
                    // Reset to 00:00 after completion
                    totalSeconds = 0;
                    updateDisplay();
                    startPauseBtn.disabled = true;
                }
            }, 1000);
        }

        function pauseTimer() {
            if (!isRunning) return;
            isRunning = false;
            clearInterval(timerInterval);
            startPauseText.textContent = 'START';
            startPauseBtn.classList.remove('pause-btn');
            startPauseBtn.classList.add('start-btn');
        }

        function resetTimer() {
            pauseTimer();
            totalSeconds = 0;
            updateDisplay();
            startPauseBtn.disabled = true;
            inputMin.value = '';
            inputSec.value = '';
        }

        // Sound & Notification
        function playCompletionSound() {
            // Simple beep sound generation
            const oscillator = AUDIO_CONTEXT.createOscillator();
            const gainNode = AUDIO_CONTEXT.createGain();

            oscillator.connect(gainNode);
            gainNode.connect(AUDIO_CONTEXT.destination);

            oscillator.type = 'sine';
            oscillator.frequency.setValueAtTime(440, AUDIO_CONTEXT.currentTime); // A4
            gainNode.gain.setValueAtTime(0, AUDIO_CONTEXT.currentTime);
            gainNode.gain.linearRampToValueAtTime(0.5, AUDIO_CONTEXT.currentTime + 0.01);

            oscillator.start(AUDIO_CONTEXT.currentTime);
            oscillator.stop(AUDIO_CONTEXT.currentTime + 0.5);
        }

        function sendNotification() {
            if (Notification.permission === "granted") {
                const notification = new Notification('501Timer', {
                    body: '타이머 시간이 종료되었습니다! 휴식 시간 또는 다음 작업 준비를 시작하세요.',
                    icon: 'https://placehold.co/48x48/7f5af0/ffffff?text=501'
                });
            }
        }
        
        // Event Listeners
        setTimerBtn.addEventListener('click', () => {
            setTimer(inputMin.value, inputSec.value);
            inputMin.blur();
            inputSec.blur();
        });

        quickTimerBtns.forEach(btn => {
            btn.addEventListener('click', (e) => {
                const seconds = parseInt(e.currentTarget.dataset.time);
                const min = Math.floor(seconds / 60);
                const sec = seconds % 60;
                setTimer(min, sec);
                // Optional: Auto start after setting quick timer
                // startTimer();
            });
        });

        startPauseBtn.addEventListener('click', () => {
            if (isRunning) {
                pauseTimer();
            } else {
                startTimer();
            }
        });

        resetBtn.addEventListener('click', resetTimer);

        // Keyboard Shortcuts
        document.addEventListener('keydown', (e) => {
            if (e.code === 'Space') {
                e.preventDefault();
                if (totalSeconds > 0) {
                    if (isRunning) {
                        pauseTimer();
                    } else {
                        startTimer();
                    }
                }
            } else if (e.code === 'Escape') {
                e.preventDefault();
                resetTimer();
            }
        });

        // Dark Mode Toggle
        function toggleDarkMode() {
            const root = document.documentElement;
            if (isDarkMode) {
                // Switch to Light Mode
                root.style.setProperty('--bg-color', '#f0f4f8');
                root.style.setProperty('--card-bg', '#ffffff');
                root.style.setProperty('--text-color', '#1a1a2e');
                root.style.setProperty('--light-bg', '#e2e8f0');
                moonIcon.classList.remove('text-yellow-300');
                moonIcon.classList.add('text-gray-700');
                isDarkMode = false;
            } else {
                // Switch to Dark Mode
                root.style.setProperty('--bg-color', '#1a1a2e');
                root.style.setProperty('--card-bg', '#2b2c49');
                root.style.setProperty('--text-color', '#ffffff');
                root.style.setProperty('--light-bg', '#3c3c62');
                moonIcon.classList.remove('text-gray-700');
                moonIcon.classList.add('text-yellow-300');
                isDarkMode = true;
            }
        }
        toggleDarkModeBtn.addEventListener('click', toggleDarkMode);
        
        // Initialize: Set default display to 00:00 and disable start
        updateDisplay();
        startPauseBtn.disabled = true;
    </script>
</body>
</html>
"""

# 2. 필수 페이지 내용 (애드센스 요구 사항)
# 이 파일들은 index.html과 동일한 디자인을 유지합니다.

PRIVACY_HTML_CONTENT = """
<!DOCTYPE html>
<html lang="ko">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>개인정보처리방침 - 501Timer</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=swap');
        :root {
            --bg-color: #1a1a2e;
            --card-bg: #2b2c49;
            --text-color: #ffffff;
            --primary-color: #7f5af0;
            --accent-color: #ff8906;
            --light-bg: #3c3c62;
        }
        body {
            font-family: 'Inter', sans-serif;
            background-color: var(--bg-color);
            color: var(--text-color);
            min-height: 100vh;
            padding-bottom: 6rem;
            display: flex;
            flex-direction: column;
            align-items: center;
        }
        .container-content {
            background-color: var(--card-bg);
            box-shadow: 0 10px 20px rgba(0, 0, 0, 0.2);
            border-radius: 1.5rem;
            max-width: 800px;
            width: 90%;
            margin-top: 4rem;
            padding: 2rem;
        }
        h1 { color: var(--primary-color); font-size: 2.25rem; }
        h2 { color: var(--accent-color); font-size: 1.5rem; border-bottom: 2px solid var(--light-bg); padding-bottom: 0.5rem; margin-top: 1.5rem; }
        p, li { line-height: 1.6; }
        footer a { color: #aaa; transition: color 0.2s; }
        footer a:hover { color: var(--primary-color); }
    </style>
</head>
<body>
    <div class="container-content">
        <h1 class="font-extrabold mb-4 text-center">501Timer 개인정보처리방침</h1>
        <p class="text-sm text-gray-400 text-center mb-6">최종 업데이트: 2025년 10월 7일</p>

        <p class="mb-4">
            501Timer는 사용자님의 개인정보를 매우 중요하게 생각합니다. 본 앱은 개인 식별이 가능한 어떠한 정보도 수집하거나 서버에 저장하지 않습니다.
        </p>

        <h2>1. 수집하는 개인정보 항목</h2>
        <p>
            501Timer는 사용자로부터 개인 정보를 **수집하지 않습니다**. 모든 타이머 설정 및 사용 기록은 사용자 기기의 웹 브라우저 내에서만 처리되며, 외부 서버로 전송되지 않습니다.
        </p>

        <h2>2. 비개인 정보 수집</h2>
        <p>
            당사는 서비스 개선을 위해 Google Analytics와 같은 표준 웹 분석 도구를 사용하여 다음과 같은 비개인 정보를 익명으로 수집할 수 있습니다.
        </p>
        <ul class="list-disc list-inside ml-4 mt-2 space-y-1">
            <li>사용자의 브라우저 종류, 장치 유형 (데스크톱, 모바일 등)</li>
            <li>앱 사용 시간 및 접속 경로 (페이지 뷰)</li>
            <li>타이머 기능 사용 패턴 (예: 25분 타이머 사용 횟수)</li>
        </ul>
        <p class="mt-2">이 정보는 사용자 경험 개선 목적으로만 사용되며, 개인을 식별하는 데 사용되지 않습니다.</p>

        <h2>3. 쿠키 (Cookies) 사용</h2>
        <p>
            501Timer는 타이머 상태, 마지막 설정값, 다크 모드 설정과 같은 기능을 **사용자님의 브라우저(로컬 저장소)**에만 저장합니다. 이는 앱을 재접속했을 때 마지막 설정을 유지하기 위한 용도입니다. 이 쿠키 정보는 외부 서버로 전송되지 않으며, 사용자님의 기기에서만 접근 및 관리됩니다.
        </p>

        <h2>4. 광고 (Google AdSense)</h2>
        <p>
            본 웹 앱은 Google AdSense를 통해 광고를 게재할 수 있습니다. Google은 광고 게재를 위해 쿠키를 사용할 수 있으며, 이는 Google의 개인정보처리방침에 따라 처리됩니다. 광고 게재자는 사용자님의 관심사를 파악하여 맞춤형 광고를 제공할 수 있으며, 이와 관련된 정보는 Google AdSense의 공식 정책을 참고해 주십시오.
        </p>

        <h2>5. 개인정보보호 책임자 및 문의</h2>
        <p>
            본 개인정보처리방침에 대한 문의사항이나 의견이 있으시면, 아래 연락처로 문의해 주십시오.
        </p>
        <p class="mt-2">
            이름: (사용자님의 성함 또는 닉네임) - 아산의 60세 AI 앱 개발자<br>
            이메일: (연락 가능한 이메일 주소를 입력해 주세요 - 예: your.email@example.com)<br>
        </p>
    </div>
    
    <footer class="w-full bg-card-bg border-t border-gray-700 mt-12 p-6 shadow-inner text-center text-sm text-gray-500">
        <div class="max-w-4xl mx-auto flex flex-wrap justify-center gap-x-6 gap-y-2">
            <a href="index.html" class="text-gray-400 hover:text-primary-color font-medium">홈으로 (Home)</a>
            <span class="text-gray-500">|</span>
            <a href="terms.html" class="text-gray-400 hover:text-primary-color font-medium">이용약관 (Terms of Service)</a>
            <span class="text-gray-500">|</span>
            <a href="contact.html" class="text-gray-400 hover:text-primary-color font-medium">연락처 (Contact)</a>
        </div>
        <p class="mt-3 text-xs">© 2025 501Timer. All Rights Reserved.</p>
    </footer>
</body>
</html>
"""

TERMS_HTML_CONTENT = """
<!DOCTYPE html>
<html lang="ko">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>이용약관 - 501Timer</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=swap');
        :root {
            --bg-color: #1a1a2e;
            --card-bg: #2b2c49;
            --text-color: #ffffff;
            --primary-color: #7f5af0;
            --accent-color: #ff8906;
            --light-bg: #3c3c62;
        }
        body {
            font-family: 'Inter', sans-serif;
            background-color: var(--bg-color);
            color: var(--text-color);
            min-height: 100vh;
            padding-bottom: 6rem;
            display: flex;
            flex-direction: column;
            align-items: center;
        }
        .container-content {
            background-color: var(--card-bg);
            box-shadow: 0 10px 20px rgba(0, 0, 0, 0.2);
            border-radius: 1.5rem;
            max-width: 800px;
            width: 90%;
            margin-top: 4rem;
            padding: 2rem;
        }
        h1 { color: var(--primary-color); font-size: 2.25rem; }
        h2 { color: var(--accent-color); font-size: 1.5rem; border-bottom: 2px solid var(--light-bg); padding-bottom: 0.5rem; margin-top: 1.5rem; }
        p, li { line-height: 1.6; }
        footer a { color: #aaa; transition: color 0.2s; }
        footer a:hover { color: var(--primary-color); }
    </style>
</head>
<body>
    <div class="container-content">
        <h1 class="font-extrabold mb-4 text-center">501Timer 이용약관</h1>
        <p class="text-sm text-gray-400 text-center mb-6">시행일: 2025년 10월 7일</p>

        <h2>1. 서비스의 목적 및 범위</h2>
        <p>
            501Timer 웹 앱은 사용자에게 개인 생산성 향상을 위한 시간 측정 및 관리 기능을 제공하는 것을 목적으로 합니다. 본 서비스는 타이머 기능만을 제공하며, 데이터 저장이나 사용자 간의 상호작용 기능은 포함하지 않습니다.
        </p>

        <h2>2. 사용자의 의무</h2>
        <p>
            사용자는 본 서비스를 개인의 생산성 증진 목적으로만 사용할 수 있으며, 다음 행위를 금지합니다.
        </p>
        <ul class="list-disc list-inside ml-4 mt-2 space-y-1">
            <li>본 서비스를 상업적으로 재판매하거나 무단으로 복제하는 행위</li>
            <li>서비스의 안정적인 운영을 방해하는 행위</li>
            <li>관련 법령 및 사회 통념에 위배되는 행위</li>
        </ul>

        <h2>3. 서비스의 변경 및 중단</h2>
        <p>
            개발자는 서비스의 향상 및 유지보수를 위해 언제든지 서비스 내용 및 디자인을 변경할 수 있습니다. 서비스 운영상 중대한 문제가 발생하거나 개발자의 사정으로 인해 서비스를 중단하게 될 경우, 최소 30일 이전에 웹사이트를 통해 공지합니다.
        </p>

        <h2>4. 면책 조항</h2>
        <p>
            501Timer는 무료로 제공되는 서비스이며, 타이머 사용으로 인해 발생하는 모든 결과(예: 업무 성과, 시간 관리 실패)에 대해 어떠한 책임도 지지 않습니다. 사용자는 본인의 책임하에 서비스를 이용해야 합니다.
        </p>

        <h2>5. 저작권</h2>
        <p>
            본 웹 앱의 모든 디자인, 코드 및 콘텐츠에 대한 저작권은 개발자에게 있습니다. 무단 복제 및 사용을 금지합니다.
        </p>
    </div>
    
    <footer class="w-full bg-card-bg border-t border-gray-700 mt-12 p-6 shadow-inner text-center text-sm text-gray-500">
        <div class="max-w-4xl mx-auto flex flex-wrap justify-center gap-x-6 gap-y-2">
            <a href="index.html" class="text-gray-400 hover:text-primary-color font-medium">홈으로 (Home)</a>
            <span class="text-gray-500">|</span>
            <a href="privacy.html" class="text-gray-400 hover:text-primary-color font-medium">개인정보처리방침 (Privacy Policy)</a>
            <span class="text-gray-500">|</span>
            <a href="contact.html" class="text-gray-400 hover:text-primary-color font-medium">연락처 (Contact)</a>
        </div>
        <p class="mt-3 text-xs">© 2025 501Timer. All Rights Reserved.</p>
    </footer>
</body>
</html>
"""

CONTACT_HTML_CONTENT = """
<!DOCTYPE html>
<html lang="ko">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>연락처 - 501Timer</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=swap');
        :root {
            --bg-color: #1a1a2e;
            --card-bg: #2b2c49;
            --text-color: #ffffff;
            --primary-color: #7f5af0;
            --accent-color: #ff8906;
            --light-bg: #3c3c62;
        }
        body {
            font-family: 'Inter', sans-serif;
            background-color: var(--bg-color);
            color: var(--text-color);
            min-height: 100vh;
            padding-bottom: 6rem;
            display: flex;
            flex-direction: column;
            align-items: center;
        }
        .container-content {
            background-color: var(--card-bg);
            box-shadow: 0 10px 20px rgba(0, 0, 0, 0.2);
            border-radius: 1.5rem;
            max-width: 600px;
            width: 90%;
            margin-top: 4rem;
            padding: 2rem;
            text-align: center;
        }
        h1 { color: var(--primary-color); font-size: 2.25rem; }
        h2 { color: var(--accent-color); font-size: 1.5rem; margin-top: 1.5rem; }
        .contact-info p { line-height: 1.8; margin-top: 1rem; }
        footer a { color: #aaa; transition: color 0.2s; }
        footer a:hover { color: var(--primary-color); }
    </style>
</head>
<body>
    <div class="container-content">
        <h1 class="font-extrabold mb-4">501Timer 연락처</h1>
        
        <p class="text-lg text-gray-300">
            사용 문의, 기능 제안 또는 오류 보고 등 모든 의견을 환영합니다.
        </p>

        <div class="contact-info mt-8 p-6 rounded-xl border border-gray-700 bg-light-bg">
            <h2 class="font-semibold mb-4 border-b border-gray-600 pb-2 inline-block">개발자 정보</h2>
            <p class="text-left">
                <span class="font-bold text-accent-color">개발자:</span> 아산의 60세 AI 앱 개발자<br>
                <span class="font-bold text-accent-color">거주지:</span> 대한민국 아산시<br>
                <span class="font-bold text-accent-color">이메일:</span> **(연락 가능한 이메일 주소를 입력해 주세요 - 예: your.email@example.com)**
            </p>
        </div>
        
        <p class="mt-8 text-sm text-gray-400">
            **참고:** 이 이메일은 서비스 관련 문의에만 사용되며, 광고 또는 스팸성 메일에는 회신하지 않을 수 있습니다.
        </p>
    </div>
    
    <footer class="w-full bg-card-bg border-t border-gray-700 mt-12 p-6 shadow-inner text-center text-sm text-gray-500">
        <div class="max-w-4xl mx-auto flex flex-wrap justify-center gap-x-6 gap-y-2">
            <a href="index.html" class="text-gray-400 hover:text-primary-color font-medium">홈으로 (Home)</a>
            <span class="text-gray-500">|</span>
            <a href="privacy.html" class="text-gray-400 hover:text-primary-color font-medium">개인정보처리방침 (Privacy Policy)</a>
            <span class="text-gray-500">|</span>
            <a href="terms.html" class="text-gray-400 hover:text-primary-color font-medium">이용약관 (Terms of Service)</a>
        </div>
        <p class="mt-3 text-xs">© 2025 501Timer. All Rights Reserved.</p>
    </footer>
</body>
</html>
"""

# --- 2. 파일 생성 및 압축 실행 함수 ---

def create_files_and_zip():
    # 현재 폴더 경로
    base_dir = os.getcwd()
    
    # 1. HTML 파일들 저장
    files_to_create = {
        'index.html': INDEX_HTML_CONTENT,
        'privacy.html': PRIVACY_HTML_CONTENT,
        'terms.html': TERMS_HTML_CONTENT,
        'contact.html': CONTACT_HTML_CONTENT
    }

    print("--- 1. HTML 파일 생성 중 ---")
    file_list = []
    for filename, content in files_to_create.items():
        filepath = os.path.join(base_dir, filename)
        try:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)
            print(f"✅ 파일 생성 완료: {filename}")
            file_list.append(filename)
        except Exception as e:
            print(f"❌ 파일 생성 실패: {filename} - 오류: {e}")
            return # 파일 생성 실패 시 종료

    # 2. ZIP 파일 압축
    zip_filename = '501Timer_Deployment.zip'
    zip_filepath = os.path.join(base_dir, zip_filename)

    print("\n--- 2. ZIP 파일 압축 중 ---")
    try:
        with zipfile.ZipFile(zip_filepath, 'w', zipfile.ZIP_DEFLATED) as zf:
            for file_to_zip in file_list:
                zf.write(file_to_zip, os.path.basename(file_to_zip))
        print(f"✅ 압축 파일 생성 완료: {zip_filename}")
        print("\n========================================================")
        print(f"🎉 배포 준비 완료! 이제 이 파일만 업로드하시면 됩니다.")
        print(f"   > 파일 이름: {zip_filename}")
        print("========================================================")
    except Exception as e:
        print(f"❌ ZIP 파일 압축 실패: {e}")

if __name__ == '__main__':
    create_files_and_zip()

