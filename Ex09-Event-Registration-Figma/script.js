const form = document.getElementById("regForm");
const confirmation = document.getElementById("confirmation");

form.addEventListener("submit", (e) => {
    e.preventDefault();
    const name = document.getElementById("fullName").value.trim();
    const regNo = document.getElementById("regNo").value.trim();
    const dept = document.getElementById("dept").value;
    const track = document.getElementById("track").value;
    const passId = "TF26-" + Math.floor(1000 + Math.random() * 9000);

    confirmation.innerHTML = `
        <strong>Registration Confirmed!</strong><br>
        Pass ID: <strong>${passId}</strong><br>
        Participant: ${name} (${regNo}, ${dept})<br>
        Track: ${track}
    `;
    confirmation.classList.remove("hidden");
    form.reset();
});
