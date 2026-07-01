document.addEventListener('DOMContentLoaded', () => {
    // UI Elements
    const searchInput = document.getElementById('searchInput');
    const searchBtn = document.getElementById('searchBtn');
    const voiceBtn = document.getElementById('voiceBtn');
    const newChatBtn = document.getElementById('newChatBtn');
    const clearHistoryBtn = document.getElementById('clearHistoryBtn');
    const chatContainer = document.getElementById('chatContainer');
    const historyList = document.getElementById('searchHistory');
    const detailPanel = document.getElementById('detailPanel');
    const detailContent = document.getElementById('detailContent');
    const placeholder = document.querySelector('.details-placeholder');
    const listeningIndicator = document.getElementById('listeningIndicator');

    let searchHistory = JSON.parse(localStorage.getItem('scheme_search_history') || '[]');
    updateHistoryUI();

    // Event Listeners
    searchBtn.addEventListener('click', performSearch);
    searchInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') performSearch();
    });

    if (voiceBtn) voiceBtn.addEventListener('click', startVoiceSearch);
    if (clearHistoryBtn) clearHistoryBtn.addEventListener('click', clearHistory);
    if (newChatBtn) newChatBtn.addEventListener('click', startNewChat);

    // --- Search Logic (Conversational) ---
    async function performSearch() {
        const query = searchInput.value.trim();
        if (!query) return;

        searchInput.value = ''; // Clear input immediately
        addToHistory(query);

        // 1. Append User Message
        appendMessage('user', query);

        // 2. Append Loading Indicator
        const responseBlockId = 'resp-' + Date.now();
        const loadingIndicator = appendLoading(responseBlockId);

        scrollToBottom();

        try {
            const response = await fetch('/api/search', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ query: query })
            });
            const data = await response.json();

            // Replace loading with results
            loadingIndicator.remove();
            if (data.results && data.results.length > 0) {
                renderResultsInChat(responseBlockId, data.results);
            } else {
                appendMessage('system', 'No matching schemes found. Try keywords like "Farmer", "Student", or "Health".', responseBlockId);
            }
        } catch (error) {
            console.error('Search error:', error);
            loadingIndicator.remove();
            appendMessage('system', 'Sorry, I encountered an error connecting to the server.', responseBlockId);
        }

        scrollToBottom();
    }

    function appendMessage(role, text, id) {
        const messageDiv = document.createElement('div');
        messageDiv.className = role === 'user' ? 'user-message' : 'system-message';
        if (id) messageDiv.id = id;

        messageDiv.innerHTML = `<div class="message-content"><p>${text}</p></div>`;
        chatContainer.appendChild(messageDiv);
        return messageDiv;
    }

    function appendLoading(id) {
        const loadingDiv = document.createElement('div');
        loadingDiv.className = 'system-message';
        loadingDiv.id = id;
        loadingDiv.innerHTML = `
            <div class="typing-indicator">
                <span></span><span></span><span></span>
            </div>
        `;
        chatContainer.appendChild(loadingDiv);
        return loadingDiv;
    }

    function renderResultsInChat(containerId, results) {
        const responseBlock = document.createElement('div');
        responseBlock.className = 'system-message';
        responseBlock.id = containerId;

        const contentDiv = document.createElement('div');
        contentDiv.className = 'message-content';
        contentDiv.innerHTML = `<p>I found ${results.length} relevant schemes for you:</p>`;

        const grid = document.createElement('div');
        grid.className = 'result-block';
        contentDiv.appendChild(grid);

        let currentIndex = 0;
        const batchSize = 8;

        function loadNextBatch() {
            const nextBatch = results.slice(currentIndex, currentIndex + batchSize);
            nextBatch.forEach(scheme => {
                const card = document.createElement('div');
                card.className = 'scheme-card fade-in-card';
                card.innerHTML = `
                    <div class="category-badge">${scheme.category} | ${scheme.state}</div>
                    <h3 style="font-size:1.1rem;margin-bottom:0.5rem">${scheme.scheme_name}</h3>
                    <p style="font-size:0.85rem;color:var(--text-muted)">${scheme.short_description}</p>
                    <div class="btn-view-card">View Full Details <i data-lucide="chevron-right"></i></div>
                `;
                card.addEventListener('click', () => fetchDetails(scheme.scheme_name));
                grid.appendChild(card);
            });

            currentIndex += batchSize;

            // Handle 'Show More' button
            const existingBtn = responseBlock.querySelector('.show-more-container');
            if (existingBtn) existingBtn.remove();

            if (currentIndex < results.length) {
                const btnContainer = document.createElement('div');
                btnContainer.className = 'show-more-container';
                btnContainer.innerHTML = `
                    <button class="show-more-btn">
                        Show More Schemes (${results.length - currentIndex} remaining)
                        <i data-lucide="chevron-down"></i>
                    </button>
                `;
                btnContainer.querySelector('button').addEventListener('click', () => {
                    btnContainer.querySelector('button').innerHTML = 'Loading...';
                    setTimeout(() => {
                        loadNextBatch();
                        scrollToBottom();
                    }, 400);
                });
                responseBlock.appendChild(btnContainer);
            }

            if (window.lucide) lucide.createIcons();
        }

        // Initial load
        loadNextBatch();

        responseBlock.appendChild(contentDiv);
        chatContainer.appendChild(responseBlock);
    }

    function scrollToBottom() {
        chatContainer.scrollTop = chatContainer.scrollHeight;
    }

    function startNewChat() {
        chatContainer.innerHTML = `
            <div class="system-message first">
                <div class="message-content">
                    <h2>Session Restarted.</h2>
                    <p>I'm ready for another search. What can I help you find?</p>
                </div>
            </div>
        `;
    }

    // --- Detail View Logic ---
    async function fetchDetails(schemeName) {
        try {
            const response = await fetch('/api/details', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ scheme_name: schemeName })
            });
            const data = await response.json();
            if (data.details) showDetails(data.details);
        } catch (error) {
            console.error('Details error:', error);
        }
    }

    function showDetails(details) {
        placeholder.classList.add('hidden');
        detailContent.classList.remove('hidden');

        document.getElementById('detailTitle').innerText = details.scheme_name;
        document.getElementById('detailCategory').innerText = `${details.category || ''} | ${details.state || ''}`;
        document.getElementById('detailObjective').innerText = details.objective || details.short_description;

        document.getElementById('detailIncome').innerText = details.income_limit || 'None';
        document.getElementById('detailAge').innerText = details.age_limit || 'None';
        document.getElementById('detailGender').innerText = details.gender_restrictions || 'All';
        document.getElementById('detailMode').innerText = details.application_mode || 'Online/Offline';

        renderList('detailBenefits', details.benefits);
        renderList('detailEligibility', details.eligibility);
        renderList('detailDocs', details.documents_required);
        renderList('detailExclusions', details.exclusions);
        renderSteps('detailProcess', details.application_process);
        renderFaqs('detailFaqs', details.faqs);
        renderLinks('detailSources', details.sources);

        document.getElementById('detailHelpline').innerText = details.helpline || 'N/A';
        updateFooterButtons(details);

        if (window.lucide) lucide.createIcons();
        detailPanel.querySelector('.detail-body').scrollTop = 0;
    }

    // --- Helper Functions ---
    function renderList(id, data) {
        const c = document.getElementById(id);
        c.innerHTML = '';
        if (!data) { c.innerText = 'No data available'; return; }
        const validData = (Array.isArray(data) ? data : [data]).filter(i => i && String(i).trim() !== '');
        if (validData.length === 0) { c.innerText = 'No data available'; return; }
        const ul = document.createElement('ul');
        validData.forEach(i => {
            const li = document.createElement('li'); li.innerText = i; ul.appendChild(li);
        });
        c.appendChild(ul);
    }

    function renderSteps(id, text) {
        const c = document.getElementById(id);
        c.innerHTML = '';
        if (!text || String(text).trim() === '') { c.innerText = 'No data available'; return; }
        const steps = text.split(/\n|Step \d+:/).filter(s => s.trim().length > 0);
        if (steps.length === 0) { c.innerText = 'No data available'; return; }
        const ul = document.createElement('ul');
        steps.forEach(s => {
            const li = document.createElement('li'); li.innerText = s.trim(); ul.appendChild(li);
        });
        c.appendChild(ul);
    }

    function renderFaqs(id, faqs) {
        const c = document.getElementById(id); c.innerHTML = '';
        if (!faqs || faqs.length === 0) { c.closest('.info-section').style.display = 'none'; return; }
        c.closest('.info-section').style.display = 'block';
        faqs.forEach(f => {
            const d = document.createElement('div'); d.style.marginBottom = '1rem';
            d.innerHTML = `<strong>Q: ${f.q}</strong><p style="margin-top:0.25rem">A: ${f.a}</p>`;
            c.appendChild(d);
        });
    }

    function renderLinks(id, links) {
        const c = document.getElementById(id); c.innerHTML = '';
        if (!links || links.length === 0) { c.closest('.info-section').style.display = 'none'; return; }
        c.closest('.info-section').style.display = 'block';
        const ul = document.createElement('ul');
        links.forEach(l => {
            const li = document.createElement('li');
            li.innerHTML = `<a href="${l.link}" target="_blank" style="color:var(--accent-blue);text-decoration:none">${l.title} →</a>`;
            ul.appendChild(li);
        });
        c.appendChild(ul);
    }

    function ensureAbsoluteUrl(url) {
        if (!url || url.trim() === '' || url.trim() === '#') return null;
        url = url.trim();
        if (!/^https?:\/\//i.test(url)) return 'https://' + url;
        return url;
    }

    function updateFooterButtons(d) {
        const wBtn = document.getElementById('btnWebsite'); 
        const websiteUrl = ensureAbsoluteUrl(d.official_website);
        if (websiteUrl) {
            wBtn.classList.remove('disabled');
            wBtn.href = websiteUrl;
            wBtn.target = '_blank';
        } else {
            wBtn.classList.add('disabled');
            wBtn.href = 'javascript:void(0)';
            wBtn.removeAttribute('target');
        }

        const uBtn = document.getElementById('btnUmang');
        if (d.umang_available) { 
            uBtn.classList.remove('disabled'); 
            uBtn.href = 'https://web.umang.gov.in/'; 
            uBtn.target = '_blank';
        } else { 
            uBtn.classList.add('disabled'); 
            uBtn.href = 'javascript:void(0)';
            uBtn.removeAttribute('target');
        }
        
        const cBtn = document.getElementById('btnCSC');
        if (d.csc_available !== false) { 
            cBtn.classList.remove('disabled'); 
            cBtn.href = 'https://register.csc.gov.in/'; 
            cBtn.target = '_blank';
        } else { 
            cBtn.classList.add('disabled'); 
            cBtn.href = 'javascript:void(0)';
            cBtn.removeAttribute('target');
        }
    }

    // --- Voice Recognition ---
    function startVoiceSearch() {
        const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
        if (!SpeechRecognition) {
            alert("Your browser does not support voice recognition. Please try Chrome.");
            return;
        }
        const recognition = new SpeechRecognition();
        recognition.lang = 'en-IN';
        recognition.onstart = () => {
            voiceBtn.classList.add('listening');
            listeningIndicator.classList.remove('hidden');
            searchInput.placeholder = "Listening...";
        };
        recognition.onresult = (event) => {
            searchInput.value = event.results[0][0].transcript;
            performSearch();
        };
        recognition.onerror = () => stopListeningState();
        recognition.onend = () => stopListeningState();
        recognition.start();
    }

    function stopListeningState() {
        voiceBtn.classList.remove('listening');
        listeningIndicator.classList.add('hidden');
        searchInput.placeholder = "Ask about government schemes...";
    }

    // --- History Management ---
    function addToHistory(query) {
        searchHistory = searchHistory.filter(h => h !== query);
        searchHistory.unshift(query);
        if (searchHistory.length > 20) searchHistory.pop();
        localStorage.setItem('scheme_search_history', JSON.stringify(searchHistory));
        updateHistoryUI(query);
    }

    function clearHistory() {
        if (confirm("Clear all search history?")) {
            searchHistory = [];
            localStorage.removeItem('scheme_search_history');
            updateHistoryUI();
        }
    }

    function updateHistoryUI(activeQuery = null) {
        historyList.innerHTML = '';
        searchHistory.forEach(q => {
            const li = document.createElement('li');
            if (q === activeQuery) li.classList.add('active');
            li.innerHTML = `<i data-lucide="search"></i> <span>${q}</span>`;
            li.onclick = () => {
                searchInput.value = q;
                performSearch();
            };
            historyList.appendChild(li);
        });
        if (window.lucide) lucide.createIcons();
    }
});

/* --- Integrated Auth Modal Logic --- */

document.addEventListener("DOMContentLoaded", () => {
    const authModal = document.getElementById("authModal");
    const profileModal = document.getElementById("profileModal");
    const openAuthBtn = document.getElementById("openAuthBtn");
    const openProfileBtn = document.getElementById("openProfileBtn");
    const closeModalBtn = document.getElementById("closeModalBtn");
    
    // Elements for switching forms
    const loginTab = document.getElementById("loginTab");
    const signupTab = document.getElementById("signupTab");
    const loginForm = document.getElementById("loginForm");
    const signupForm = document.getElementById("signupForm");
    const tabIndicator = document.querySelector(".tab-indicator");
    const footerText = document.getElementById("footerText");
    const authSubtitle = document.getElementById("authSubtitle");

    // Modal Control Functions
    function openModal(modalId) {
        const modal = document.getElementById(modalId);
        if (!modal) return;
        modal.classList.remove("hidden");
        setTimeout(() => modal.classList.add("active"), 10);
        if (window.lucide) lucide.createIcons();
    }

    function closeAllModals() {
        document.querySelectorAll(".modal-overlay").forEach(modal => {
            modal.classList.remove("active");
            setTimeout(() => modal.classList.add("hidden"), 300);
        });
    }

    // Button Listeners
    if (openAuthBtn) openAuthBtn.onclick = () => openModal("authModal");
    if (openProfileBtn) openProfileBtn.onclick = () => openModal("profileModal");
    if (closeModalBtn) closeModalBtn.onclick = closeAllModals;

    // Close on click outside (for all modals)
    document.querySelectorAll(".modal-overlay").forEach(modal => {
        modal.addEventListener("click", (e) => {
            if (e.target === modal) closeAllModals();
        });
    });

    // Global Key Listener (Escape)
    window.addEventListener("keydown", (e) => {
        if (e.key === "Escape") closeAllModals();
    });

    // Helper to close and switch (for auth flow)
    function closeModalAndOpenProfile() {
        authModal.classList.remove("active");
        setTimeout(() => {
            authModal.classList.add("hidden");
            openModal("profileModal");
        }, 300);
    }
    window.triggerProfile = closeModalAndOpenProfile;

    // --- Tab Switching ---
    function setActiveTab(tab) {
        if (tab === "login") {
            loginTab.classList.add("active");
            signupTab.classList.remove("active");
            loginForm.classList.add("active");
            signupForm.classList.remove("active");
            tabIndicator.style.transform = "translateX(0)";
            authSubtitle.innerText = "Welcome back! Please enter your details.";
            footerText.innerHTML = `Don\'t have an account? <a href="#" id="switchSignup">Sign up</a>`;
        } else {
            signupTab.classList.add("active");
            loginTab.classList.remove("active");
            signupForm.classList.add("active");
            loginForm.classList.remove("active");
            tabIndicator.style.transform = "translateX(100%)";
            authSubtitle.innerText = "Join SchemeIQ to track your eligibility.";
            footerText.innerHTML = `Already have an account? <a href="#" id="switchLogin">Login</a>`;
        }
        attachFooterLink();
    }

    function attachFooterLink() {
        const signupLink = document.getElementById("switchSignup");
        const loginLink = document.getElementById("switchLogin");
        if (signupLink) signupLink.onclick = (e) => { e.preventDefault(); setActiveTab("signup"); };
        if (loginLink) loginLink.onclick = (e) => { e.preventDefault(); setActiveTab("login"); };
    }

    loginTab.onclick = () => setActiveTab("login");
    signupTab.onclick = () => setActiveTab("signup");
    attachFooterLink();

    // --- Password Toggle ---
    document.querySelectorAll(".toggle-password").forEach(btn => {
        btn.onclick = (e) => {
            e.preventDefault();
            const fieldId = btn.getAttribute("data-target");
            const field = document.getElementById(fieldId);
            const icon = btn.querySelector("i");
            if (field.type === "password") {
                field.type = "text";
                icon.setAttribute("data-lucide", "eye-off");
            } else {
                field.type = "password";
                icon.setAttribute("data-lucide", "eye");
            }
            if (window.lucide) lucide.createIcons();
        };
    });

    // --- Basic Validation ---
    function showError(id, message) {
        const el = document.getElementById(id);
        if (el) el.textContent = message;
    }

    function clearErrors() {
        document.querySelectorAll(".error-msg").forEach(el => el.textContent = "");
    }

    loginForm.onsubmit = (e) => {
        e.preventDefault();
        clearErrors();
        const iden = document.getElementById("loginIdentifier").value.trim();
        const pass = document.getElementById("loginPassword").value.trim();
        let valid = true;
        if (!iden) { showError("loginIdentifierError", "Identifier is required"); valid = false; }
        if (!pass) { showError("loginPasswordError", "Password is required"); valid = false; }
        if (valid) { window.triggerProfile(); closeModal(); }
    };

    signupForm.onsubmit = (e) => {
        e.preventDefault();
        clearErrors();
        const user = document.getElementById("signupUsername").value.trim();
        const phone = document.getElementById("signupPhone").value.trim();
        const pass = document.getElementById("signupPassword").value.trim();
        const conf = document.getElementById("signupConfirmPassword").value.trim();
        let valid = true;
        
        if (!user) { showError("signupUsernameError", "Username is required"); valid = false; }
        if (!phone) { showError("signupPhoneError", "Phone is required"); valid = false; }
        if (!pass) { showError("signupPasswordError", "Password is required"); valid = false; }
        if (pass !== conf) { showError("signupConfirmPasswordError", "Passwords do not match"); valid = false; }
        
        if (valid) { window.triggerProfile(); closeModal(); }
    };
});


/* --- Profile Completion Logic --- */

document.addEventListener("DOMContentLoaded", () => {
    const profileModal = document.getElementById("profileModal");
    const profileForm = document.getElementById("profileForm");
    const authModal = document.getElementById("authModal");

    function openProfileModal() {
        // Close auth modal first
        authModal.classList.remove("active");
        setTimeout(() => {
            authModal.classList.add("hidden");
            profileModal.classList.remove("hidden");
            setTimeout(() => profileModal.classList.add("active"), 10);
            if (window.lucide) lucide.createIcons();
        }, 300);
    }

    function closeProfileModal() {
        profileModal.classList.remove("active");
        setTimeout(() => profileModal.classList.add("hidden"), 300);
    }

    // Intercept Auth Success
    // We already have onsubmit listeners in the previous block.
    // I will add a proxy or just update the logic.
    // For this demo, I will globally expose openProfileModal or re-attach.

    window.triggerProfile = openProfileModal;

    // Validation for Profile
    profileForm.onsubmit = (e) => {
        e.preventDefault();
        
        // Clear previous errors
        profileModal.querySelectorAll(".error-msg").forEach(el => el.textContent = "");
        
        let isValid = true;
        const requiredFields = [
            { id: "profName", err: "profNameError", msg: "Full Name is required" },
            { id: "profAge", err: "profAgeError", msg: "Age is required" },
            { id: "profGender", err: "profGenderError", msg: "Please select gender" },
            { id: "profPhone", err: "profPhoneError", msg: "Phone number is required" },
            { id: "profAddress", err: "profAddressError", msg: "Address is required" },
            { id: "profDistrict", err: "profDistrictError", msg: "District is required" },
            { id: "profState", err: "profStateError", msg: "Please select state" },
            { id: "profOccupation", err: "profOccupationError", msg: "Please select occupation" },
            { id: "profIncome", err: "profIncomeError", msg: "Annual Income is required" },
            { id: "profLand", err: "profLandError", msg: "Land Ownership info is required" }
        ];

        requiredFields.forEach(field => {
            const val = document.getElementById(field.id).value.trim();
            if (!val) {
                document.getElementById(field.err).textContent = field.msg;
                isValid = false;
            }
        });

        if (isValid) {
            profileForm.submit();
        } else {
            // Scroll to first error
            const firstError = profileModal.querySelector(".error-msg:not(:empty)");
            if (firstError) firstError.scrollIntoView({ behavior: "smooth", block: "center" });
        }
    };
});

