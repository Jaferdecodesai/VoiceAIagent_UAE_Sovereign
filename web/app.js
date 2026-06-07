const timeline = [
  {
    time: "09:12",
    title: "Inbound call completed",
    detail: "Caller asked for a real-estate viewing in Downtown Dubai.",
  },
  {
    time: "09:13",
    title: "Transcript saved",
    detail: "Deepgram transcript and Jais summary attached to CRM.",
  },
  {
    time: "09:14",
    title: "WhatsApp sent",
    detail: "Arabic-English confirmation template queued through provider.",
  },
  {
    time: "09:18",
    title: "Booking intent detected",
    detail: "Cal.com availability check marked as next action.",
  },
];

const timelineList = document.querySelector("#timeline-list");
const callsCount = document.querySelector("#calls-count");
const bookingsCount = document.querySelector("#bookings-count");
const messagesCount = document.querySelector("#messages-count");
const liveState = document.querySelector("#live-state");

function renderTimeline(items) {
  timelineList.innerHTML = items
    .map(
      (item) => `
        <li>
          <div>
            <b>${item.title}</b>
            <p>${item.detail}</p>
          </div>
          <span>${item.time}</span>
        </li>
      `,
    )
    .join("");
}

document.querySelector("#simulate-call").addEventListener("click", () => {
  const callCount = Number(callsCount.textContent) + 1;
  callsCount.textContent = String(callCount);
  messagesCount.textContent = String(Number(messagesCount.textContent) + 1);

  timeline.unshift({
    time: new Date().toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" }),
    title: "Demo call simulated",
    detail: "CRM event, transcript placeholder, and WhatsApp follow-up were added.",
  });
  renderTimeline(timeline.slice(0, 5));
});

document.querySelector("#toggle-status").addEventListener("click", () => {
  liveState.textContent = liveState.textContent === "Staging" ? "Live" : "Staging";
});

renderTimeline(timeline);
