const expressionEl = document.getElementById("expression");
const resultEl = document.getElementById("result");
const historyList = document.getElementById("historyList");

let current = "";
const history = [];

function updateDisplay(preview = "") {
    expressionEl.textContent = current || " ";
    resultEl.textContent = preview !== "" ? preview : (current || "0");
}

function safeEvaluate(expr) {
    // Allow only digits, operators, decimal point, and whitespace
    const cleaned = expr.replace(/%/g, "/100");
    if (!/^[0-9+\-*/.() ]+$/.test(cleaned)) {
        throw new Error("Invalid expression");
    }
    const fn = new Function(`"use strict"; return (${cleaned});`);
    const value = fn();
    if (!Number.isFinite(value)) {
        throw new Error("Math Error");
    }
    return Number(value.toPrecision(12));
}

function addHistory(expr, value) {
    history.unshift({ expr, value });
    if (history.length > 15) history.pop();
    renderHistory();
}

function renderHistory() {
    if (history.length === 0) {
        historyList.innerHTML = `<li class="empty">No calculations yet.</li>`;
        return;
    }
    historyList.innerHTML = history.map((item) => `
        <li><span>${item.expr} =</span><strong>${item.value}</strong></li>
    `).join("");
}

function handleValue(val) {
    const operators = "+-*/";
    if (operators.includes(val) && current === "" && val !== "-") return;
    if (operators.includes(val) && operators.includes(current.slice(-1))) {
        current = current.slice(0, -1) + val;
    } else {
        current += val;
    }
    updateDisplay();
}

function calculate() {
    if (!current) return;
    try {
        const value = safeEvaluate(current);
        addHistory(current, value);
        current = String(value);
        updateDisplay(value);
    } catch {
        updateDisplay("Error");
        current = "";
    }
}

document.querySelectorAll(".key").forEach((btn) => {
    btn.addEventListener("click", () => {
        const { value, action } = btn.dataset;
        if (action === "clear") {
            current = "";
            updateDisplay("0");
        } else if (action === "backspace") {
            current = current.slice(0, -1);
            updateDisplay();
        } else if (action === "equals") {
            calculate();
        } else if (value) {
            handleValue(value);
        }
    });
});

document.getElementById("clearHistory").addEventListener("click", () => {
    history.length = 0;
    renderHistory();
});

document.addEventListener("keydown", (e) => {
    if (/^[0-9+\-*/.%]$/.test(e.key)) {
        handleValue(e.key);
    } else if (e.key === "Enter" || e.key === "=") {
        e.preventDefault();
        calculate();
    } else if (e.key === "Backspace") {
        current = current.slice(0, -1);
        updateDisplay();
    } else if (e.key === "Escape") {
        current = "";
        updateDisplay("0");
    }
});
