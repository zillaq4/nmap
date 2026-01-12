function startScan() {
    const ip = document.getElementById('ip').value;
    const output = document.getElementById('output');

    output.textContent = 'Scanning...';

    fetch("/scan", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ ip: ip })
        })
        .then(response => response.json())
        .then(data => {
            if (data.error) {
                output.textContent = 'Error: ' + data.error;
            } else {
                output.textContent = data.result;
            }
        })

    .catch(() => {
        output.textContent = 'An error occurred while scanning.';
    });
}