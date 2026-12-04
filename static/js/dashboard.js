// Filtro visual rápido na tabela de exemplo (sem back-end)
const searchInput = document.getElementById('searchStock');
const tableRows = document.querySelectorAll('#stockTableBody tr');

if (searchInput && tableRows.length > 0) {
    searchInput.addEventListener('input', (e) => {
        const term = e.target.value.toLowerCase().trim();

        tableRows.forEach((row) => {
            const text = row.textContent.toLowerCase();
            row.style.display = text.includes(term) ? '' : 'none';
        });
    });
}