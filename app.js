
const form = document.querySelector("#contactForm");

form.addEventListener("submit", async (e) => {
    e.preventDefault();

    const email = document.querySelector("#email").value;
    const message = document.querySelector("#message").value;

    try {
        const response = await fetch("http://127.0.0.1:7777/api/send-message", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                email: email,
                message: message
            })
        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.error);
        }

        alert("Telegramga yuborildi!");
        form.reset();

    } catch (error) {
        alert("Xatolik: " + error.message);
    }
});
