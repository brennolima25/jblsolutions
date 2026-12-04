const searchForn = document.getElementById('searchFornecedor');
const fornRows = document.querySelectorAll('#fornecedoresTableBody tr');
const totalForn = document.getElementById('totalFornecedores');

function filtrarFornecedores() {
    const termo = searchForn ? searchForn.value.toLowerCase().trim() : '';
    let visiveis = 0;

    fornRows.forEach((row) => {
        const texto = row.textContent.toLowerCase();
        if (texto.includes(termo)) {
            row.style.display = '';
            visiveis++;
        } else {
            row.style.display = 'none';
        }
    });

    if (totalForn) {
        totalForn.textContent = visiveis;
    }
}

if (searchForn) {
    searchForn.addEventListener('input', filtrarFornecedores);
}