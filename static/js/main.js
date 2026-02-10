// Simple JS to handle like toggling via AJAX and smooth textarea UX.

function getCookie(name) {
  const cookieValue = document.cookie
    .split("; ")
    .find((row) => row.startsWith(name + "="));
  if (!cookieValue) return null;
  return decodeURIComponent(cookieValue.split("=")[1]);
}

function setupLikeButtons() {
  const buttons = document.querySelectorAll(".like-button");
  const csrftoken = getCookie("csrftoken");

  buttons.forEach((btn) => {
    btn.addEventListener("click", async (e) => {
      e.preventDefault();
      const url = btn.dataset.likeUrl;
      if (!url || !csrftoken) return;

      try {
        const res = await fetch(url, {
          method: "POST",
          headers: {
            "X-CSRFToken": csrftoken,
            "X-Requested-With": "XMLHttpRequest",
          },
        });
        if (!res.ok) return;
        const data = await res.json();
        const countSpan = btn.querySelector(".like-count");
        if (countSpan && typeof data.likes_count === "number") {
          countSpan.textContent = data.likes_count;
        }
        if (data.liked) {
          btn.classList.add("liked");
        } else {
          btn.classList.remove("liked");
        }
      } catch (err) {
        console.error("Error toggling like", err);
      }
    });
  });
}

function setupAutoGrowTextareas() {
  document.querySelectorAll("textarea").forEach((ta) => {
    const resize = () => {
      ta.style.height = "auto";
      ta.style.height = ta.scrollHeight + "px";
    };
    ta.addEventListener("input", resize);
    resize();
  });
}

document.addEventListener("DOMContentLoaded", () => {
  setupLikeButtons();
  setupAutoGrowTextareas();
});

