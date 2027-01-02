const LANG_STORAGE_KEY = 'cetveldenerede_lang';

window.i18n = {
    currentLanguage: window.ENV.DEFAULT_LANGUAGE,

    translations: {
        tr: {
            appName: 'CetveldeNerede',
            pageTitle: 'CetveldeNerede — Tarih ve Olay Zaman Çizelgesi',
            loading: 'Yükleniyor...',
            addEvent: '+ Olay Ekle',
            goToDate: 'Git',
            goToLatest: 'Son Olay',

            theme: {
                toggleLight: 'Açık Tema',
                toggleDark: 'Koyu Tema'
            },

            zoomLevel1: 'Yıllar',
            zoomLevel2: 'Aylar',
            zoomLevel3: 'Günler',
            zoomLevel4: 'Saatler',

            months: {
                full: [
                    'Ocak', 'Şubat', 'Mart', 'Nisan', 'Mayıs', 'Haziran',
                    'Temmuz', 'Ağustos', 'Eylül', 'Ekim', 'Kasım', 'Aralık'
                ],
                short: [
                    'Oca', 'Şub', 'Mar', 'Nis', 'May', 'Haz',
                    'Tem', 'Ağu', 'Eyl', 'Eki', 'Kas', 'Ara'
                ]
            },

            days: {
                full: [
                    'Pazar', 'Pazartesi', 'Salı', 'Çarşamba', 'Perşembe', 'Cuma', 'Cumartesi'
                ],
                short: ['Paz', 'Pzt', 'Sal', 'Çar', 'Per', 'Cum', 'Cmt']
            },

            categories: {
                all: 'Tümü',
                teknoloji: 'Teknoloji',
                bilim: 'Bilim',
                tarih: 'Tarih',
                kültür: 'Kültür',
                spor: 'Spor',
                politika: 'Politika',
                diğer: 'Diğer',
                film: 'Film'
            },

            today: 'Bugün',
            now: 'Şimdi',

            errorLoading: 'Olaylar yüklenirken hata oluştu',
            errorNoEvents: 'Henüz olay eklenmemiş',

            closeModal: 'Kapat',

            panel: {
                detailsTitle: 'Olay Detayları',
                listTitle: 'Olay Listesi',
                editLink: 'Düzenle',
                detailsPlaceholder: 'Olay Listesi üzerinden seçilen bir olayın detayları burada görünecektir.',
                noEventsFound: 'Bu kategoride olay bulunamadı.',
                noSearchResults: 'Aramanızla eşleşen olay bulunamadı.',
                searchPlaceholder: 'Başlık, açıklama veya yıl ara...',
                clearSearch: 'Aramayı temizle',
                shareLink: 'Bağlantıyı Kopyala',
                linkCopied: 'Kopyalandı!',
                prevEvent: 'Önceki',
                nextEvent: 'Sonraki'
            },

            details: {
                sourcesTitle: 'Kaynaklar'
            },

            timeline: {
                canvasAriaLabel: 'Etkileşimli tarih ve olay zaman çizelgesi',
                erasLabel: 'Dönemler',
                zoomIn: 'Yakınlaştır',
                zoomOut: 'Uzaklaştır'
            },

            modal: {
                newTitle: 'Yeni Olay Ekle',
                editTitle: 'Olayı Düzenle',
                title: 'Başlık',
                date: 'Tarih',
                time: 'Saat (İsteğe bağlı)',
                category: 'Kategori',
                selectPlaceholder: 'Seçiniz',
                otherCategory: 'Özel Kategori',
                description: 'Açıklama',
                sources: 'Kaynaklar',
                sourcesPlaceholder: '- https://ornek.com\n- https://digerornek.com',
                cancel: 'İptal',
                create: 'Oluştur',
                update: 'Güncelle'
            },

            buttons: {
                edit: 'Düzenle',
                delete: 'Sil'
            },

            sort: {
                newest: 'En Yeni Üstte',
                oldest: 'En Eski Üstte'
            }
        },

        en: {
            appName: 'CetveldeNerede',
            pageTitle: 'CetveldeNerede — Event Timeline',
            loading: 'Loading...',
            addEvent: '+ Add Event',
            goToDate: 'Go',
            goToLatest: 'Latest',

            theme: {
                toggleLight: 'Light Mode',
                toggleDark: 'Dark Mode'
            },

            zoomLevel1: 'Years',
            zoomLevel2: 'Months',
            zoomLevel3: 'Days',
            zoomLevel4: 'Hours',

            months: {
                full: [
                    'January', 'February', 'March', 'April', 'May', 'June',
                    'July', 'August', 'September', 'October', 'November', 'December'
                ],
                short: [
                    'Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
                    'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'
                ]
            },

            days: {
                full: [
                    'Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'
                ],
                short: ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat']
            },

            categories: {
                all: 'All',
                teknoloji: 'Technology',
                bilim: 'Science',
                tarih: 'History',
                kültür: 'Culture',
                spor: 'Sports',
                politika: 'Politics',
                diğer: 'Other',
                film: 'Film'
            },

            today: 'Today',
            now: 'Now',

            errorLoading: 'Error loading events',
            errorNoEvents: 'No events yet',

            closeModal: 'Close',

            panel: {
                detailsTitle: 'Event Details',
                listTitle: 'Event List',
                editLink: 'Edit',
                detailsPlaceholder: 'Details for a selected event from the list will appear here.',
                noEventsFound: 'No events found in this category.',
                noSearchResults: 'No events match your search.',
                searchPlaceholder: 'Search title, description, or year...',
                clearSearch: 'Clear search',
                shareLink: 'Copy Link',
                linkCopied: 'Copied!',
                prevEvent: 'Previous',
                nextEvent: 'Next'
            },

            details: {
                sourcesTitle: 'Sources'
            },

            timeline: {
                canvasAriaLabel: 'Interactive historical event timeline',
                erasLabel: 'Eras',
                zoomIn: 'Zoom In',
                zoomOut: 'Zoom Out'
            },

            modal: {
                newTitle: 'Add New Event',
                editTitle: 'Edit Event',
                title: 'Title',
                date: 'Date',
                time: 'Time (Optional)',
                category: 'Category',
                selectPlaceholder: 'Select...',
                otherCategory: 'Custom Category',
                description: 'Description',
                sources: 'Sources',
                sourcesPlaceholder: '- https://example.com\n- https://anotherexample.com',
                cancel: 'Cancel',
                create: 'Create',
                update: 'Update'
            },

            buttons: {
                edit: 'Edit',
                delete: 'Delete'
            },

            sort: {
                newest: 'Newest First',
                oldest: 'Oldest First'
            }
        }
    },

    t(key) {
        const keys = key.split('.');
        let value = this.translations[this.currentLanguage];

        for (const k of keys) {
            if (value && typeof value === 'object') {
                value = value[k];
            } else {
                return key;
            }
        }

        return value || key;
    },

    setLanguage(lang) {
        if (!this.translations[lang]) return;
        this.currentLanguage = lang;
        try {
            localStorage.setItem(LANG_STORAGE_KEY, lang);
        } catch (e) {
            // Ignore storage errors
        }
        document.documentElement.lang = lang;
        document.title = this.t('pageTitle');
        this.updateDOM();
    },

    updateDOM() {
        document.querySelectorAll('[data-i18n]').forEach(element => {
            const key = element.getAttribute('data-i18n');
            element.textContent = this.t(key);
        });
        document.querySelectorAll('[data-i18n-placeholder]').forEach(element => {
            const key = element.getAttribute('data-i18n-placeholder');
            element.placeholder = this.t(key);
        });
        document.querySelectorAll('[data-i18n-aria-label]').forEach(element => {
            const key = element.getAttribute('data-i18n-aria-label');
            element.setAttribute('aria-label', this.t(key));
        });
    },

    formatDate(date, format = 'full') {
        if (!(date instanceof Date)) {
            date = new Date(date);
        }

        const day = date.getDate();
        const month = date.getMonth();
        const year = date.getFullYear();

        if (format === 'full') {
            return `${day} ${this.t('months.full')[month]} ${year}`;
        } else if (format === 'short') {
            return `${day} ${this.t('months.short')[month]} ${year}`;
        } else if (format === 'yearMonth') {
            return `${this.t('months.full')[month]} ${year}`;
        }

        return date.toLocaleString(this.currentLanguage);
    }
};

function initI18n() {
    let savedLang = window.ENV.DEFAULT_LANGUAGE;
    try {
        const stored = localStorage.getItem(LANG_STORAGE_KEY);
        if (stored && window.i18n.translations[stored]) {
            savedLang = stored;
        }
    } catch (e) {
        // Ignore storage errors
    }
    window.i18n.setLanguage(savedLang);
}

window.t = (key) => window.i18n.t(key);
window.formatDate = (date, format) => window.i18n.formatDate(date, format);
