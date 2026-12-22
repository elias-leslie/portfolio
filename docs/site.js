// The walkthrough has no service connection. Every transition uses the same
// two invented sessions so the visitor can compare outcomes and start over.
const steps = [
  {
    app: "Aico", scope: "Sessions", state: ["Running", "Running"],
    prompt: "Two sessions attached to lab-01", heading: "Leave the desk",
    copy: "A log review and a release check are running together. Close the desktop view and pick up the same work on your phone.",
    action: "Switch to phone"
  },
  {
    app: "Aico", scope: "Phone · Needs you", state: ["Needs review", "Running"],
    prompt: "Review an unfamiliar destination", heading: "A request needs you",
    copy: "Aico’s companion app, Tether, shows both sessions on your phone. The log review wants to use an unfamiliar service. Look at the network evidence before deciding.",
    action: "Inspect traffic"
  },
  {
    app: "Ominull", scope: "Traffic · Observe", state: ["Would block", "Allowed"],
    prompt: "Preview only · No network change", heading: "Choose the scope",
    copy: "Both sessions reach the same destination. The release check needs it. Compare a rule for just the log review with isolating the whole host.",
    action: "Limit log review", alternate: "Isolate host"
  },
  {
    app: "Ominull", scope: "Traffic · Lab policy", state: ["Blocked", "Allowed"],
    prompt: "One session restricted · Verification passed", heading: "The release continues",
    copy: "The test connection from the log review fails. The release check still gets through. The rule applied to one session on this lab machine.",
    action: "Return to Aico"
  },
  {
    app: "Aico", scope: "Sessions · Review complete", state: ["Complete", "Complete"],
    prompt: "Local report ready · Release check passed", heading: "Finish the work",
    copy: "The log review used a local report instead. The release check finished without interruption. A narrow decision spared the other job.",
    action: "Run again"
  },
  {
    app: "Ominull", scope: "Host isolation · Simulation", state: ["Blocked", "Blocked"],
    prompt: "Both test connections refused", heading: "A wider impact",
    copy: "Isolating the host cut off both jobs from this destination. That may be right for a compromised host. Here, only one session needed a restriction.",
    action: "Undo and reconsider"
  }
];

const node = id => document.getElementById(id);
const advance = node("advance");
const back = node("back");
const other = document.createElement("button");
other.textContent = "Isolate host";
other.className = "back";
other.type = "button";
advance.after(other);

function render(index) {
  const step = steps[index];
  const focusChange = document.activeElement === other || document.activeElement === back;
  const traffic = step.app === "Ominull";
  const handset = index === 1;
  const info = traffic ? ["203.0.113.8 · 443", "203.0.113.8 · 443"] : ["Session 01 · Codex", "Session 02 · Codex"];
  const records = ["Log review", "Release check"].map((title, row) => {
    const status = step.state[row];
    const caution = ["Blocked", "Needs review", "Would block"].includes(status);
    return `<div class="record"><div><b>${title}</b><small>${info[row]}</small></div>
      <span class="status${caution ? " attention" : ""}">${status}</span></div>`;
  });
  node("scene").innerHTML = `
    <div class="console${handset ? " handset" : ""}">
      <div class="console-head"><b><span class="app-mark">${traffic ? "◎" : "›_"}</span>${step.app}</b><span class="label">Lab 01</span></div>
      <div class="sys"><span>${step.scope}</span><span>Linux</span></div>
      ${records.join("")}<div class="terminal">${step.prompt}</div>
    </div>`;
  node("step-label").textContent = index === 5 ? "Alternate outcome" : "Step 0" + (index + 1) + " / 05";
  node("step-name").textContent = step.heading;
  node("step-copy").textContent = step.copy;
  advance.textContent = step.action;
  advance.onclick = () => render(index === 5 ? 2 : (index + 1) % 5);
  other.hidden = !step.alternate;
  other.onclick = () => render(5);
  back.hidden = index === 0 || index === 5;
  back.onclick = () => render(index - 1);
  if (focusChange) advance.focus({preventScroll:true});
}
render(0);
