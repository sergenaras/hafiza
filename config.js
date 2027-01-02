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

    COLORS: {
        background: '#FFFFFF',
        text: '#212121',
        textLight: '#757575',
        textVeryLight: '#BDBDBD',

        ruler: '#E0E0E0',
        todayMarker: '#E53935',
        hoverMarker: '#1E88E5',

        yearLine: '#BDBDBD',
        yearLineThick: '#757575',
        monthLine: '#EEEEEE',
        dayLine: '#F5F5F5',

        eventBar: '#757575',
        eventBarHover: '#1E88E5'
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
