const state = {
    currentRepo: null,
    view: 'landing' // 'landing', 'loading', 'query'
};

const dom = {
    landingView: document.getElementById('landing-view'),
    loadingView: document.getElementById('loading-view'),
    queryView: document.getElementById('query-view'),
    repoUrlInput: document.getElementById('repo-url'),
    loadBtn: document.getElementById('load-btn'),
    chatHistory: document.getElementById('chat-history'),
    queryInput: document.getElementById('query-input'),
    sendBtn: document.getElementById('send-btn')
};

function switchView(newView) {
    state.view = newView;
    [dom.landingView, dom.loadingView, dom.queryView].forEach(v => v.classList.remove('active'));
    
    if (newView === 'landing') dom.landingView.classList.add('active');
    if (newView === 'loading') dom.loadingView.classList.add('active');
    if (newView === 'query') dom.queryView.classList.add('active');
}

async function loadRepo() {
    const repoUrl = dom.repoUrlInput.value.trim();
    if (!repoUrl) return alert('Please enter a repository URL');

    state.currentRepo = repoUrl;
    switchView('loading');

    try {
        const response = await fetch('/repo/load', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ repo_url: repoUrl })
        });

        const data = await response.json();
        
        if (response.ok) {
            console.log('Repo loaded:', data);
            switchView('query');
            addAiMessage("Success! The repository has been indexed. What would you like to know?");
        } else {
            alert('Error: ' + (data.detail || 'Failed to load repository'));
            switchView('landing');
        }
    } catch (err) {
        console.error(err);
        alert('Network error while loading repository');
        switchView('landing');
    }
}

async function sendQuery() {
    const question = dom.queryInput.value.trim();
    if (!question || !state.currentRepo) return;

    addUserMessage(question);
    dom.queryInput.value = '';
    
    // Add a temporary loading message for the AI
    const loadingId = addAiLoadingMessage();

    try {
        const response = await fetch('/repo/query', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                repo_url: state.currentRepo,
                question: question
            })
        });

        const data = await response.json();
        removeMessage(loadingId);

        if (response.ok) {
            addAiMessage(data.answer, data.sources);
        } else {
            addAiMessage("Error: " + (data.detail || "Something went wrong."));
        }
    } catch (err) {
        console.error(err);
        removeMessage(loadingId);
        addAiMessage("Network error. Please try again.");
    }
}

function addUserMessage(text) {
    const div = document.createElement('div');
    div.className = 'message user-message';
    div.textContent = text;
    dom.chatHistory.appendChild(div);
    scrollToBottom();
}

function addAiMessage(text, sources = []) {
    const div = document.createElement('div');
    div.className = 'message ai-message';
    
    // Simple markdown-ish bold handling
    const formattedText = text.replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>');
    div.innerHTML = `<div>${formattedText.replace(/\n/g, '<br>')}</div>`;

    if (sources && sources.length > 0) {
        const sourceDiv = document.createElement('div');
        sourceDiv.className = 'sources';
        sourceDiv.innerHTML = '<strong>Sources:</strong><br>';
        
        // Remove duplicates and show first 3
        const uniqueFiles = [...new Set(sources.map(s => s.file.split('\\').pop().split('/').pop()))].slice(0, 3);
        
        uniqueFiles.forEach(file => {
            const span = document.createElement('span');
            span.className = 'source-item';
            span.textContent = file;
            sourceDiv.appendChild(span);
        });
        div.appendChild(sourceDiv);
    }

    dom.chatHistory.appendChild(div);
    scrollToBottom();
}

function addAiLoadingMessage() {
    const id = 'msg-' + Date.now();
    const div = document.createElement('div');
    div.className = 'message ai-message';
    div.id = id;
    div.innerHTML = '<em>Thinking...</em>';
    dom.chatHistory.appendChild(div);
    scrollToBottom();
    return id;
}

function removeMessage(id) {
    const el = document.getElementById(id);
    if (el) el.remove();
}

function scrollToBottom() {
    dom.chatHistory.scrollTop = dom.chatHistory.scrollHeight;
}

// Event Listeners
dom.loadBtn.addEventListener('click', loadRepo);
dom.sendBtn.addEventListener('click', sendQuery);
dom.repoUrlInput.addEventListener('keypress', (e) => {
    if (e.key === 'Enter') loadRepo();
});
dom.queryInput.addEventListener('keypress', (e) => {
    if (e.key === 'Enter') sendQuery();
});

// Initialization
switchView('landing');
