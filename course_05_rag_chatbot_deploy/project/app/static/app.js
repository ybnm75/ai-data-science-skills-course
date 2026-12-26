const healthBadge = document.querySelector("#healthBadge");
const messages = document.querySelector("#messages");
const chatForm = document.querySelector("#chatForm");
const questionInput = document.querySelector("#questionInput");
const sendButton = document.querySelector("#sendButton");
const indexButton = document.querySelector("#indexButton");
const sourcesBox = document.querySelector("#sources");
const sourceCount = document.querySelector("#sourceCount");
const suggestionButtons = document.querySelectorAll("[data-question]");

function setBusy(isBusy) {
  sendButton.disabled = isBusy;
  indexButton.disabled = isBusy;
  questionInput.disabled = isBusy;
}

function setHealth(text, className) {
  healthBadge.textContent = text;
  healthBadge.className = `badge ${className}`;
}

function appendMessage(role, text) {
  const article = document.createElement("article");
  article.className = `message ${role}`;

  const avatar = document.createElement("div");
  avatar.className = "avatar";
  avatar.textContent = role === "user" ? "YOU" : "AI";

  const bubble = document.createElement("div");
  bubble.className = "bubble";
  bubble.textContent = text;

  article.append(avatar, bubble);
  messages.append(article);
  messages.scrollTop = messages.scrollHeight;
}

function renderSources(sources) {
  sourceCount.textContent = String(sources.length);
  sourcesBox.innerHTML = "";

  if (!sources.length) {
    const empty = document.createElement("p");
    empty.className = "empty";
    empty.textContent = "No sources returned.";
    sourcesBox.append(empty);
    return;
  }

  for (const source of sources) {
    const item = document.createElement("article");
    item.className = "source";

    const title = document.createElement("strong");
    title.textContent = `${source.source} # ${source.section}`;

    const score = document.createElement("span");
    score.textContent = `score ${Number(source.score).toFixed(3)}`;

    const text = document.createElement("p");
    text.textContent = source.text.length > 280 ? `${source.text.slice(0, 280)}...` : source.text;

    item.append(title, score, text);
    sourcesBox.append(item);
  }
}

async function requestJson(url, options = {}) {
  const response = await fetch(url, {
    headers: { "Content-Type": "application/json", ...(options.headers || {}) },
    ...options,
  });
  const data = await response.json();
  if (!response.ok) {
    throw new Error(data.detail || `Request failed with status ${response.status}`);
  }
  return data;
}

async function checkHealth() {
  try {
    await requestJson("/health");
    setHealth("Online", "ok");
  } catch (error) {
    setHealth("Offline", "bad");
  }
}

indexButton.addEventListener("click", async () => {
  setBusy(true);
  appendMessage("assistant", "Indexing documents...");
  try {
    const data = await requestJson("/index", { method: "POST" });
    appendMessage("assistant", `Indexed ${data.indexed_chunks} chunks.`);
  } catch (error) {
    appendMessage("assistant", `Index failed: ${error.message}`);
  } finally {
    setBusy(false);
  }
});

suggestionButtons.forEach((button) => {
  button.addEventListener("click", () => {
    questionInput.value = button.dataset.question;
    questionInput.focus();
  });
});

chatForm.addEventListener("submit", async (event) => {
  event.preventDefault();
  const question = questionInput.value.trim();
  if (!question) return;

  appendMessage("user", question);
  questionInput.value = "";
  setBusy(true);

  try {
    const data = await requestJson("/chat", {
      method: "POST",
      body: JSON.stringify({ question }),
    });
    appendMessage("assistant", data.answer);
    renderSources(data.sources || []);
  } catch (error) {
    appendMessage("assistant", `Chat failed: ${error.message}`);
  } finally {
    setBusy(false);
    questionInput.focus();
  }
});

checkHealth();
