const form = document.getElementById("genForm");
const output = document.getElementById("output");
const promptBox = document.getElementById("prompt");
const copyBtn = document.getElementById("copyBtn");
const copyPromptBtn = document.getElementById("copyPromptBtn");

function getFormData() {
  const formData = new FormData(form);
  const outputs = formData.getAll("outputs");

  return {
    brand: formData.get("brand") || "",
    product_name: formData.get("product_name") || "",
    product_type: formData.get("product_type") || "",
    material: formData.get("material") || "",
    price: formData.get("price") || "",
    audience: formData.get("audience") || "",
    occasion: formData.get("occasion") || "",
    keywords: formData.get("keywords") || "",
    usp: formData.get("usp") || "",
    cta: formData.get("cta") || "",
    language: formData.get("language") || "English",
    tone: formData.get("tone") || "Luxury/premium",
    length: formData.get("length") || "medium",
    outputs: outputs.length ? outputs : ["instagram caption"],
  };
}

async function generateContent(payload) {
  output.textContent = "Generating...";
  promptBox.textContent = "";

  const response = await fetch("/generate", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });

  const data = await response.json();
  promptBox.textContent = data.prompt || "";

  if (!response.ok) {
    output.textContent = data.error || "Error generating content.";
    return;
  }

  output.textContent = data.content || "No content received.";
}

form.addEventListener("submit", (event) => {
  event.preventDefault();
  const payload = getFormData();
  generateContent(payload);
});

function setCopiedState(button) {
  const originalText = button.textContent;
  button.disabled = true;
  button.textContent = "Copied";
  button.classList.add("copied");
  setTimeout(() => {
    button.textContent = originalText;
    button.classList.remove("copied");
    button.disabled = false;
  }, 1600);
}

copyBtn.addEventListener("click", () => {
  if (!output.textContent) return;
  navigator.clipboard.writeText(output.textContent).then(() => {
    setCopiedState(copyBtn);
  });
});

copyPromptBtn.addEventListener("click", () => {
  if (!promptBox.textContent) return;
  navigator.clipboard.writeText(promptBox.textContent).then(() => {
    setCopiedState(copyPromptBtn);
  });
});
