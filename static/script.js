async function updateTable() {
    // Fetch the data from the JSON file
    const response = await fetch('/api/packets');
    const data = await response.json();
    // Update the table body with the new data
    const tableBody = document.getElementById('row-count').textContent = data.count; // Update the row count in the header
    // build one row for each packet in the data
    const rowCount = document.getElementById('table-body').innerHTML = data.packets.map(packet => `
        <tr>
            <td>${packet.time}</td>
            <td>${packet.source}</td>
            <td>${packet.destination}</td>
            <td>${packet.protocol}</td>
            <td>${packet.size}</td>
        </tr>
    `).join('');
}

updateTable();
setInterval(updateTable, 1000); // Update every 1 second


