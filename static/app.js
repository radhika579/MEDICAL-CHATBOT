const messagesEl = document.querySelector("#messages");
const formEl = document.querySelector("#chat-form");
const inputEl = document.querySelector("#message-input");
const sendButtonEl = document.querySelector("#send-button");
const statusLineEl = document.querySelector("#status-line");

let isGenerating = false;

function currentTimeLabel() {
  return new Intl.DateTimeFormat([], {
    hour: "numeric",
    minute: "2-digit",
  }).format(new Date());
}

function scrollToLatest() {
  messagesEl.scrollTop = messagesEl.scrollHeight;
}

function createAvatar(role) {
  const avatar = document.createElement("div");
  avatar.className = "message-avatar";
  avatar.textContent = role === "user" ? "You" : "Dr";
  avatar.setAttribute("aria-hidden", "true");
  return avatar;
}

function createMessageBubble(text, options = {}) {
  const bubble = document.createElement("div");
  bubble.className = options.error ? "message-bubble error" : "message-bubble";

  const paragraph = document.createElement("p");
  paragraph.textContent = text;
  bubble.appendChild(paragraph);

  return bubble;
}

function createFileIcon() {
  const icon = document.createElementNS("http://www.w3.org/2000/svg", "svg");
  icon.setAttribute("viewBox", "0 0 24 24");
  icon.setAttribute("aria-hidden", "true");

  const path = document.createElementNS("http://www.w3.org/2000/svg", "path");
  path.setAttribute("d", "M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8Z");
  const fold = document.createElementNS("http://www.w3.org/2000/svg", "path");
  fold.setAttribute("d", "M14 2v6h6");
  const line = document.createElementNS("http://www.w3.org/2000/svg", "path");
  line.setAttribute("d", "M16 13H8");

  icon.append(path, fold, line);
  return icon;
}

function appendSources(stack, sources = []) {
  if (!sources.length) {
    return;
  }

  const sourceList = document.createElement("div");
  sourceList.className = "source-list";

  sources.forEach((source, index) => {
    const chip = document.createElement("span");
    chip.className = "source-chip";
    chip.title = source.preview || source.source || "Source";
    chip.appendChild(createFileIcon());

    const page = source.page ? ` page ${source.page}` : "";
    const label = document.createElement("span");
    label.textContent = `Source ${index + 1}${page}`;
    chip.appendChild(label);

    sourceList.appendChild(chip);
  });

  stack.appendChild(sourceList);
}

function appendMessage(role, text, options = {}) {
  const row = document.createElement("article");
  row.className = `message-row ${role}`;

  const avatar = createAvatar(role);
  const stack = document.createElement("div");
  stack.className = "message-stack";

  stack.appendChild(createMessageBubble(text, options));
  appendSources(stack, options.sources);

  const time = document.createElement("time");
  time.className = "message-time";
  time.textContent = currentTimeLabel();
  stack.appendChild(time);

  row.append(avatar, stack);
  messagesEl.appendChild(row);
  scrollToLatest();
  return row;
}

function showTypingIndicator() {
  const row = document.createElement("article");
  row.className = "message-row assistant";
  row.id = "typing-indicator";

  const avatar = createAvatar("assistant");
  const stack = document.createElement("div");
  stack.className = "message-stack";

  const bubble = document.createElement("div");
  bubble.className = "message-bubble typing-bubble";
  bubble.setAttribute("aria-label", "Dr. Mira is typing");

  for (let index = 0; index < 3; index += 1) {
    const dot = document.createElement("span");
    dot.className = "typing-dot";
    bubble.appendChild(dot);
  }

  stack.appendChild(bubble);
  row.append(avatar, stack);
  messagesEl.appendChild(row);
  scrollToLatest();
}

function hideTypingIndicator() {
  const typingIndicator = document.querySelector("#typing-indicator");
  if (typingIndicator) {
    typingIndicator.remove();
  }
}

function setGenerating(nextValue) {
  isGenerating = nextValue;
  inputEl.disabled = nextValue;
  sendButtonEl.disabled = nextValue;
  statusLineEl.textContent = nextValue
    ? "Dr. Mira is thinking with care..."
    : "Take your time. Share what is on your mind.";
}

function resizeInput() {
  inputEl.style.height = "auto";
  inputEl.style.height = `${Math.min(inputEl.scrollHeight, 132)}px`;
}

async function sendMessage(message) {
  setGenerating(true);
  showTypingIndicator();

  try {
    const response = await fetch("/api/chat", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ message }),
    });

    const payload = await response.json();
    hideTypingIndicator();

    if (!response.ok) {
      throw new Error(payload.error || "The assistant could not answer right now.");
    }

    appendMessage("assistant", payload.answer, { sources: payload.sources || [] });
  } catch (error) {
    hideTypingIndicator();
    appendMessage("assistant", error.message, { error: true });
  } finally {
    setGenerating(false);
    inputEl.focus();
  }
}

formEl.addEventListener("submit", (event) => {
  event.preventDefault();
  if (isGenerating) {
    return;
  }

  const message = inputEl.value.trim();
  if (!message) {
    return;
  }

  appendMessage("user", message);
  inputEl.value = "";
  resizeInput();
  sendMessage(message);
});

inputEl.addEventListener("input", resizeInput);

inputEl.addEventListener("keydown", (event) => {
  if (event.key === "Enter" && !event.shiftKey) {
    event.preventDefault();
    formEl.requestSubmit();
  }
});

resizeInput();
scrollToLatest();
