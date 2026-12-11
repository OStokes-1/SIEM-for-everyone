async function updateTable() {
    const response = await fetch('data.json');
    const data = await response.json();
    const tableBody = document.getElementById('row-count').textContent = data.row-count;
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


