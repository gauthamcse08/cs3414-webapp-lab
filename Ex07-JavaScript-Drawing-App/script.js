const canvas = document.getElementById("canvas");
const ctx = canvas.getContext("2d");
const colorPicker = document.getElementById("colorPicker");
const sizePicker = document.getElementById("sizePicker");
const sizeVal = document.getElementById("sizeVal");
const fillToggle = document.getElementById("fillToggle");

let tool = "brush";
let drawing = false;
let startX = 0;
let startY = 0;
let snapshot = null;
const undoStack = [];

function fillWhiteBackground() {
    ctx.fillStyle = "#ffffff";
    ctx.fillRect(0, 0, canvas.width, canvas.height);
}
fillWhiteBackground();

function saveState() {
    if (undoStack.length >= 25) undoStack.shift();
    undoStack.push(ctx.getImageData(0, 0, canvas.width, canvas.height));
}

function getPos(e) {
    const rect = canvas.getBoundingClientRect();
    const clientX = e.touches ? e.touches[0].clientX : e.clientX;
    const clientY = e.touches ? e.touches[0].clientY : e.clientY;
    return {
        x: (clientX - rect.left) * (canvas.width / rect.width),
        y: (clientY - rect.top) * (canvas.height / rect.height),
    };
}

function startDraw(e) {
    drawing = true;
    saveState();
    const pos = getPos(e);
    startX = pos.x;
    startY = pos.y;
    snapshot = ctx.getImageData(0, 0, canvas.width, canvas.height);

    ctx.beginPath();
    ctx.lineWidth = Number(sizePicker.value);
    ctx.lineCap = "round";
    ctx.lineJoin = "round";
    ctx.strokeStyle = tool === "eraser" ? "#ffffff" : colorPicker.value;
    ctx.fillStyle = colorPicker.value;
    ctx.moveTo(startX, startY);
}

function draw(e) {
    if (!drawing) return;
    e.preventDefault();
    const pos = getPos(e);

    if (tool === "brush" || tool === "eraser") {
        ctx.lineTo(pos.x, pos.y);
        ctx.stroke();
        return;
    }

    ctx.putImageData(snapshot, 0, 0);
    ctx.beginPath();

    if (tool === "line") {
        ctx.moveTo(startX, startY);
        ctx.lineTo(pos.x, pos.y);
        ctx.stroke();
    } else if (tool === "rect") {
        const w = pos.x - startX;
        const h = pos.y - startY;
        if (fillToggle.checked) ctx.fillRect(startX, startY, w, h);
        else ctx.strokeRect(startX, startY, w, h);
    } else if (tool === "circle") {
        const r = Math.hypot(pos.x - startX, pos.y - startY);
        ctx.arc(startX, startY, r, 0, Math.PI * 2);
        if (fillToggle.checked) ctx.fill();
        else ctx.stroke();
    }
}

function stopDraw() {
    drawing = false;
    ctx.closePath();
}

canvas.addEventListener("mousedown", startDraw);
canvas.addEventListener("mousemove", draw);
window.addEventListener("mouseup", stopDraw);

canvas.addEventListener("touchstart", startDraw, { passive: false });
canvas.addEventListener("touchmove", draw, { passive: false });
window.addEventListener("touchend", stopDraw);

document.querySelectorAll(".tool").forEach((btn) => {
    btn.addEventListener("click", () => {
        document.querySelectorAll(".tool").forEach((b) => b.classList.remove("active"));
        btn.classList.add("active");
        tool = btn.dataset.tool;
    });
});

sizePicker.addEventListener("input", () => {
    sizeVal.textContent = sizePicker.value;
});

document.getElementById("undoBtn").addEventListener("click", () => {
    if (undoStack.length === 0) return;
    const prev = undoStack.pop();
    ctx.putImageData(prev, 0, 0);
});

document.getElementById("clearBtn").addEventListener("click", () => {
    saveState();
    fillWhiteBackground();
});

document.getElementById("saveBtn").addEventListener("click", () => {
    const link = document.createElement("a");
    link.download = "drawing.png";
    link.href = canvas.toDataURL("image/png");
    link.click();
});
