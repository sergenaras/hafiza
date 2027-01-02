window.ENV = {
    GITHUB_USERNAME: 'sergenaras',
    REPO_NAME: 'cetveldenerede',
    BRANCH: 'main',

    get EVENTS_JSON_URL() {
        return './events/events.json';
    },

    get GITHUB_ISSUE_URL() {
        return `https://github.com/${this.GITHUB_USERNAME}/${this.REPO_NAME}/issues/new?template=new-event.yml&title=Yeni+Olay:+`;
    },

    ZOOM_LEVELS: [
        { id: 1, pixelsPerYear: 100, showDays: false, showMonths: false },
        { id: 2, pixelsPerYear: 1200, showDays: false, showMonths: true },
        { id: 3, pixelsPerYear: 365 * 50, showDays: true, showMonths: true },
        { id: 4, pixelsPerYear: 365 * 24 * 60, showDays: true, showMonths: true, showHours: true }
    ],

    CATEGORY_COLORS: {
        tarih: '#B45309',
        politika: '#BE123C',
        bilim: '#047857',
        teknoloji: '#1D4ED8',
        'kültür': '#7C3AED',
        spor: '#0E7490',
        'diğer': '#475569'
    },

    THEME_COLORS: {
        light: {
            background: '#FFFFFF',
            text: '#18181B',
            textLight: '#52525B',
            textVeryLight: '#71717A',
            ruler: '#E4E0D8',
            todayMarker: '#C83E37',
            hoverMarker: '#2563EB',
            yearLine: '#D4CFC4',
            yearLineThick: '#78716C',
            monthLine: '#ECE8DF',
            dayLine: '#F3F0E8',
            eventBar: '#71717A',
            eventBarHover: '#C83E37',
            badgeBg: 'rgba(255, 255, 255, 0.94)',
            badgeBorder: '#E4E0D8',
            badgeText: '#18181B',
            hoverPillBg: '#18181B',
            hoverPillText: '#FFFFFF'
        },
        dark: {
            background: '#161920',
            text: '#F4F4F5',
            textLight: '#A1A1AA',
            textVeryLight: '#71717A',
            ruler: '#2A303D',
            todayMarker: '#F87171',
            hoverMarker: '#60A5FA',
            yearLine: '#323949',
            yearLineThick: '#64748B',
            monthLine: '#232834',
            dayLine: '#1D222D',
            eventBar: '#94A3B8',
            eventBarHover: '#F87171',
            badgeBg: 'rgba(22, 25, 32, 0.94)',
            badgeBorder: '#2E3545',
            badgeText: '#F4F4F5',
            hoverPillBg: '#F4F4F5',
            hoverPillText: '#111318'
        }
    },

    COLORS: {
        background: '#FFFFFF',
        text: '#18181B',
        textLight: '#52525B',
        textVeryLight: '#71717A',
        ruler: '#E4E0D8',
        todayMarker: '#C83E37',
        hoverMarker: '#2563EB',
        yearLine: '#D4CFC4',
        yearLineThick: '#78716C',
        monthLine: '#ECE8DF',
        dayLine: '#F3F0E8',
        eventBar: '#71717A',
        eventBarHover: '#C83E37',
        badgeBg: 'rgba(255, 255, 255, 0.94)',
        badgeBorder: '#E4E0D8',
        badgeText: '#18181B',
        hoverPillBg: '#18181B',
        hoverPillText: '#FFFFFF'
    },

    LAYOUT: {
        rulerYOffset: 0,
        infoBoxY: 80,
        eventBarBaseY: -60,
        markerLineLength: 40,
        monthLabelOffset: 25
    },

    EVENT_BAR_HEIGHT: 8,
    EVENT_BAR_SPACING: 4,
    EVENT_MAX_STACK: 5,

    ANIMATION_DURATION: 300,
    ANIMATION_EASING: 'easeOutCubic',

    PINCH_ZOOM_SENSITIVITY: 2,
    MIN_PINCH_DISTANCE: 50,
    DOUBLE_CLICK_DELAY: 300,

    DEFAULT_LANGUAGE: 'tr',

    CACHE_DURATION: 5 * 60 * 1000
};
