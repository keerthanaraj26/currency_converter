document.getElementById("convertBtn").addEventListener("click", async function () {
    const amount = document.getElementById("amount").value;
    const from = document.getElementById("from").value;
    const to = document.getElementById("to").value;
    const resultEl = document.getElementById("result");

    if (!amount) {
        resultEl.innerText = "Please enter an amount";
        return;
    }

    try {
        const res = await fetch("/convert/", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
                amount: Number(amount),
                from_currency: from,
                to_currency: to
            })
        });

        const data = await res.json();
        if (res.ok) {
            resultEl.innerText = "Converted Amount: " + data.converted_amount;
        } else {
            resultEl.innerText = "Error: " + (data.error || "Conversion failed");
        }
    } catch (err) {
        console.error(err);
        resultEl.innerText = "Error: Could not reach server";
    }
});
