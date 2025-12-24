let storedChunks = [];
let topicChunkMap = {};
let selectedTopic = "";

/* Upload PDF */
async function uploadPDF() {
  const fileInput = document.getElementById("pdfFile");
  const loader = document.getElementById("loader");
  const topicsDiv = document.getElementById("topics");
  const chatSection = document.getElementById("chatSection");

  if (!fileInput.files.length) {
    alert("Select a PDF");
    return;
  }

  topicsDiv.innerHTML = "";
  chatSection.classList.add("hidden");

  loader.classList.remove("hidden");
  loader.innerText = "Processing document...";

  const formData = new FormData();
  formData.append("file", fileInput.files[0]);

  const res = await fetch("/upload-pdf", {
    method: "POST",
    body: formData
  });

  const data = await res.json();
  loader.classList.add("hidden");

  storedChunks = data.chunks;
  topicChunkMap = data.topic_chunk_map;

  showTopics(data.topics);
}

/* Show topics */
function showTopics(topics) {
  const container = document.getElementById("topics");
  container.innerHTML = "";

  Object.keys(topics).forEach(topic => {
    const card = document.createElement("div");
    card.className = "topic-card";
    card.innerText = topic;
    card.onclick = () => selectTopic(topic);
    container.appendChild(card);
  });
}

/* Select topic */
async function selectTopic(topic) {
  selectedTopic = topic;

  const chatSection = document.getElementById("chatSection");
  const chatBox = document.getElementById("chatBox");
  const title = document.getElementById("selectedTopic");

  chatSection.classList.remove("hidden");
  chatBox.innerHTML = "";
  title.innerText = topic;

  addBotMessage("Preparing summary...", "document");

  const chunkIds = topicChunkMap[topic] || [];
  const relevantChunks = storedChunks.filter(c =>
    chunkIds.includes(c.chunk_id)
  );

  const res = await fetch("/summary", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      topic,
      chunks: relevantChunks,
      topic_chunk_map: { [topic]: chunkIds }
    })
  });

  const data = await res.json();
  chatBox.innerHTML = "";
  addBotMessage(data.summary, "document");
}

/* Ask question */
async function askQuestion() {
  const input = document.getElementById("questionInput");
  const question = input.value.trim();
  if (!question) return;

  input.value = "";
  addUserMessage(question);

  const chunkIds = topicChunkMap[selectedTopic];
  const relevantChunks = storedChunks.filter(c =>
    chunkIds.includes(c.chunk_id)
  );

  const res = await fetch("/chat", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      topic: selectedTopic,
      question,
      chunks: relevantChunks,
      topic_chunk_map: { [selectedTopic]: chunkIds }
    })
  });

  const data = await res.json();
  addBotMessage(data.answer, data.source);
}

/* Helpers */
function addUserMessage(text) {
  const box = document.getElementById("chatBox");
  const div = document.createElement("div");
  div.className = "chat-card user-card";
  div.innerText = text;
  box.appendChild(div);
  box.scrollTop = box.scrollHeight;
}

function addBotMessage(text, source) {
  const box = document.getElementById("chatBox");
  const div = document.createElement("div");
  div.className = "chat-card bot-card";

  const tag = `
    <div class="source-tag ${source}">
      ${source === "document" ? "📘 From Document" : "🌐 General Knowledge"}
    </div>
  `;

  div.innerHTML = tag + text.replace(/\n/g, "<br>");
  box.appendChild(div);
  box.scrollTop = box.scrollHeight;
}
