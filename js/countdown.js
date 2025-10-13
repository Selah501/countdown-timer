class CountdownTimer {
    constructor() {
        this.timer = null;
        this.totalSeconds = 0;
        this.remainingSeconds = 0;
        this.isRunning = false;
        this.isPaused = false;
        this.currentTheme = 'dark';
        this.activePreset = null;
        this.isFullscreen = false;

        this.initializeElements();
        this.attachEventListeners();
        this.loadSettings();
        this.updateDisplay();
        this.updateButtons();
        this.updateNavigationButtons();
    }

    initializeElements() {
        // Timer display elements
        this.minutesDisplay = document.getElementById('minutes');
        this.secondsDisplay = document.getElementById('seconds');
        this.progressBar = document.getElementById('progressBar');
        this.status = document.getElementById('status');

        // Control elements
        this.startBtn = document.getElementById('startBtn');
        this.pauseBtn = document.getElementById('pauseBtn');
        this.resetBtn = document.getElementById('resetBtn');

        // Custom input elements
        this.customMinutes = document.getElementById('customMinutes');
        this.customSeconds = document.getElementById('customSeconds');
        this.setCustomBtn = document.getElementById('setCustomTime');

        // Preset buttons
        this.presetButtons = document.querySelectorAll('.preset-btn');

        // Navigation and utility buttons
        this.backBtn = document.getElementById('backBtn');
        this.forwardBtn = document.getElementById('forwardBtn');
        this.themeToggle = document.getElementById('themeToggle');
        this.fullscreenBtn = document.getElementById('fullscreenBtn');

        // Audio element
        this.timerSound = document.getElementById('timerSound');
    }

    attachEventListeners() {
        // Control button listeners
        this.startBtn.addEventListener('click', () => this.startTimer());
        this.pauseBtn.addEventListener('click', () => this.pauseTimer());
        this.resetBtn.addEventListener('click', () => this.resetTimer());

        // Custom time setting
        this.setCustomBtn.addEventListener('click', () => this.setCustomTime());
        this.customMinutes.addEventListener('keypress', (e) => {
            if (e.key === 'Enter') this.setCustomTime();
        });
        this.customSeconds.addEventListener('keypress', (e) => {
            if (e.key === 'Enter') this.setCustomTime();
        });

        // Preset button listeners
        this.presetButtons.forEach(btn => {
            btn.addEventListener('click', () => {
                const minutes = parseInt(btn.dataset.minutes) || 0;
                const seconds = parseInt(btn.dataset.seconds) || 0;
                const totalSeconds = (minutes * 60) + seconds;
                this.setPresetTimer(totalSeconds, btn);
            });
        });

        // Navigation buttons
        this.backBtn.addEventListener('click', () => this.goBack());
        this.forwardBtn.addEventListener('click', () => this.goForward());

        // Utility buttons
        this.themeToggle.addEventListener('click', () => this.toggleTheme());
        this.fullscreenBtn.addEventListener('click', () => this.toggleFullscreen());

        // Keyboard shortcuts
        document.addEventListener('keydown', (e) => {
            if (e.code === 'Space') {
                e.preventDefault();
                if (this.isRunning && !this.isPaused) {
                    this.pauseTimer();
                } else if (this.remainingSeconds > 0) {
                    this.startTimer();
                }
            } else if (e.code === 'Escape') {
                this.resetTimer();
            } else if (e.code === 'F11') {
                e.preventDefault();
                this.toggleFullscreen();
            }
        });

        // Fullscreen change events
        document.addEventListener('fullscreenchange', () => this.updateFullscreenButton());
        document.addEventListener('mozfullscreenchange', () => this.updateFullscreenButton());
        document.addEventListener('webkitfullscreenchange', () => this.updateFullscreenButton());
        document.addEventListener('msfullscreenchange', () => this.updateFullscreenButton());
    }

    loadSettings() {
        // Load theme
        const savedTheme = localStorage.getItem('501timer-theme') || 'dark';
        this.setTheme(savedTheme);
    }

    saveSettings() {
        localStorage.setItem('501timer-theme', this.currentTheme);
    }

    setTimer(seconds) {
        if (this.isRunning) {
            this.stopTimer();
        }

        this.totalSeconds = seconds;
        this.remainingSeconds = seconds;
        this.updateDisplay();
        this.updateProgress();
        this.updateStatus('ready');
        this.updateButtons();
    }

    setPresetTimer(totalSeconds, buttonElement) {
        // Clear previous active preset
        this.presetButtons.forEach(btn => btn.classList.remove('active'));

        // Set new active preset
        buttonElement.classList.add('active');
        this.activePreset = buttonElement;

        // Set the timer
        this.setTimer(totalSeconds);
    }

    startTimer() {
        if (this.remainingSeconds <= 0) {
            this.updateStatus('noTime');
            this.shakeContainer();
            return;
        }

        this.isRunning = true;
        this.isPaused = false;
        this.updateButtons();
        this.updateStatus('running');
        document.body.classList.add('timer-running');

        this.timer = setInterval(() => {
            this.remainingSeconds--;
            this.updateDisplay();
            this.updateProgress();

            if (this.remainingSeconds <= 0) {
                this.completeTimer();
            }
        }, 1000);
    }

    pauseTimer() {
        if (!this.isRunning) return;

        this.isPaused = true;
        this.isRunning = false;
        clearInterval(this.timer);
        this.updateButtons();
        this.updateStatus('paused');
        document.body.classList.remove('timer-running');
    }

    resetTimer() {
        this.stopTimer();

        if (this.activePreset) {
            // If there's an active preset, reset to that time
            const minutes = parseInt(this.activePreset.dataset.minutes) || 0;
            const seconds = parseInt(this.activePreset.dataset.seconds) || 0;
            this.totalSeconds = (minutes * 60) + seconds;
            this.remainingSeconds = this.totalSeconds;
        } else if (this.totalSeconds > 0) {
            // Reset to the original set time
            this.remainingSeconds = this.totalSeconds;
        } else {
            // No time set, clear everything
            this.remainingSeconds = 0;
            this.totalSeconds = 0;
            this.clearActivePreset();
        }

        this.updateDisplay();
        this.updateProgress();
        this.updateStatus(this.totalSeconds > 0 ? 'ready' : 'initial');
        this.updateButtons();
        document.body.classList.remove('timer-running', 'timer-complete');
    }

    stopTimer() {
        this.isRunning = false;
        this.isPaused = false;
        clearInterval(this.timer);
        this.updateButtons();
    }

    completeTimer() {
        this.stopTimer();
        this.remainingSeconds = 0;
        this.updateDisplay();
        this.updateProgress();
        this.updateStatus('complete');

        // Visual feedback
        document.body.classList.add('timer-complete');
        document.body.classList.remove('timer-running');

        // Play sound
        this.playCompletionSound();

        // Show notification if permitted
        this.showNotification();

        // Vibrate if supported
        if (navigator.vibrate) {
            navigator.vibrate([200, 100, 200]);
        }
    }

    setCustomTime() {
        const minutes = parseInt(this.customMinutes.value) || 0;
        const seconds = parseInt(this.customSeconds.value) || 0;

        if (minutes === 0 && seconds === 0) {
            this.shakeContainer();
            return;
        }

        // Clear active preset when setting custom time
        this.clearActivePreset();

        const totalSeconds = (minutes * 60) + seconds;
        this.setTimer(totalSeconds);

        // Clear inputs
        this.customMinutes.value = '';
        this.customSeconds.value = '';
    }

    clearActivePreset() {
        if (this.activePreset) {
            this.activePreset.classList.remove('active');
            this.activePreset = null;
        }
        this.presetButtons.forEach(btn => btn.classList.remove('active'));
    }

    updateDisplay() {
        const minutes = Math.floor(this.remainingSeconds / 60);
        const seconds = this.remainingSeconds % 60;

        this.minutesDisplay.textContent = minutes.toString().padStart(2, '0');
        this.secondsDisplay.textContent = seconds.toString().padStart(2, '0');

        // Update document title
        if (this.isRunning) {
            document.title = `${minutes.toString().padStart(2, '0')}:${seconds.toString().padStart(2, '0')} - 501Timer`;
        } else {
            document.title = '501Timer - Free Online Countdown Timer & Productivity Tool';
        }
    }

    updateProgress() {
        if (this.totalSeconds === 0) {
            this.progressBar.style.width = '0%';
            return;
        }

        const progress = ((this.totalSeconds - this.remainingSeconds) / this.totalSeconds) * 100;
        this.progressBar.style.width = `${progress}%`;
    }

    updateButtons() {
        // Start button: enabled when timer is not running and has time
        this.startBtn.disabled = this.isRunning || this.remainingSeconds <= 0;

        // Pause button: enabled only when timer is running
        this.pauseBtn.disabled = !this.isRunning;

        // Reset button: enabled when there's any time set or timer has been used
        this.resetBtn.disabled = this.totalSeconds <= 0 && this.remainingSeconds <= 0;

        // Update button text based on state
        if (this.remainingSeconds <= 0 && this.totalSeconds <= 0) {
            this.startBtn.disabled = true;
        }
    }

    updateStatus(state) {
        const statusMessages = {
            initial: 'Set your timer to get started',
            ready: 'Press START to begin countdown',
            running: 'Timer is running...',
            paused: 'Timer paused - press START to continue',
            complete: 'Time completed! 🎉',
            noTime: 'Please set a timer first'
        };

        const message = statusMessages[state] || statusMessages['initial'];
        this.status.textContent = message;
    }

    toggleTheme() {
        this.currentTheme = this.currentTheme === 'dark' ? 'light' : 'dark';
        this.setTheme(this.currentTheme);
        this.saveSettings();
    }

    setTheme(theme) {
        this.currentTheme = theme;
        document.body.setAttribute('data-theme', theme);

        const icon = this.themeToggle.querySelector('i');
        if (theme === 'dark') {
            icon.className = 'fas fa-sun';
        } else {
            icon.className = 'fas fa-moon';
        }
    }

    goBack() {
        if (window.history.length > 1) {
            window.history.back();
            this.updateNavigationButtons();
        }
    }

    goForward() {
        window.history.forward();
        this.updateNavigationButtons();
    }

    updateNavigationButtons() {
        // Note: Modern browsers don't allow checking if forward/back are available
        // So we'll enable both buttons but they'll only work if history exists
        this.backBtn.disabled = false;
        this.forwardBtn.disabled = false;
    }

    toggleFullscreen() {
        if (!this.isFullscreen) {
            if (document.documentElement.requestFullscreen) {
                document.documentElement.requestFullscreen();
            } else if (document.documentElement.mozRequestFullScreen) {
                document.documentElement.mozRequestFullScreen();
            } else if (document.documentElement.webkitRequestFullscreen) {
                document.documentElement.webkitRequestFullscreen();
            } else if (document.documentElement.msRequestFullscreen) {
                document.documentElement.msRequestFullscreen();
            }
        } else {
            if (document.exitFullscreen) {
                document.exitFullscreen();
            } else if (document.mozCancelFullScreen) {
                document.mozCancelFullScreen();
            } else if (document.webkitExitFullscreen) {
                document.webkitExitFullscreen();
            } else if (document.msExitFullscreen) {
                document.msExitFullscreen();
            }
        }
    }

    updateFullscreenButton() {
        this.isFullscreen = !!(document.fullscreenElement ||
                              document.mozFullScreenElement ||
                              document.webkitFullscreenElement ||
                              document.msFullscreenElement);

        const icon = this.fullscreenBtn.querySelector('i');
        if (this.isFullscreen) {
            icon.className = 'fas fa-compress';
            this.fullscreenBtn.title = 'Exit Fullscreen';
        } else {
            icon.className = 'fas fa-expand';
            this.fullscreenBtn.title = 'Fullscreen Mode';
        }
    }

    getCurrentState() {
        if (this.remainingSeconds <= 0 && this.totalSeconds > 0) return 'complete';
        if (this.isRunning) return 'running';
        if (this.isPaused) return 'paused';
        if (this.totalSeconds > 0) return 'ready';
        return 'initial';
    }

    shakeContainer() {
        const container = document.querySelector('.container');
        container.style.animation = 'shake 0.5s ease-in-out';
        setTimeout(() => {
            container.style.animation = '';
        }, 500);
    }

    playCompletionSound() {
        try {
            this.timerSound.currentTime = 0;
            this.timerSound.play().catch(e => {
                console.log('Could not play sound:', e);
            });
        } catch (e) {
            console.log('Sound not available:', e);
        }
    }

    showNotification() {
        if ('Notification' in window) {
            if (Notification.permission === 'granted') {
                new Notification('501Timer Completed! 🎉', {
                    body: 'Your countdown timer has finished. Time to check your progress!',
                    icon: 'data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="%2310b981"><path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm-2 15l-5-5 1.41-1.41L10 14.17l7.59-7.59L19 8l-9 9z"/></svg>',
                    badge: 'data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><circle cx="50" cy="50" r="45" fill="%23667eea"/><text x="50" y="60" text-anchor="middle" fill="white" font-size="32" font-weight="bold">501</text></svg>'
                });
            } else if (Notification.permission !== 'denied') {
                Notification.requestPermission().then(permission => {
                    if (permission === 'granted') {
                        this.showNotification();
                    }
                });
            }
        }
    }
}

// Initialize the countdown timer when the page loads
document.addEventListener('DOMContentLoaded', () => {
    new CountdownTimer();

    // Request notification permission on user interaction
    document.addEventListener('click', () => {
        if ('Notification' in window && Notification.permission === 'default') {
            Notification.requestPermission();
        }
    }, { once: true });
});

// Service Worker registration for PWA features (optional)
if ('serviceWorker' in navigator) {
    window.addEventListener('load', () => {
        navigator.serviceWorker.register('/sw.js')
            .then(registration => {
                console.log('SW registered: ', registration);
            })
            .catch(registrationError => {
                console.log('SW registration failed: ', registrationError);
            });
    });
}