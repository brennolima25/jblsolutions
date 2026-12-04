const searchInput = document.getElementById('searchProduto');
const statusFilter = document.getElementById('statusFilter');
const rows = document.querySelectorAll('#produtosTableBody tr');
const totalVisible = document.getElementById('totalVisible');

function filtrarProdutos() {
    const termo = searchInput ? searchInput.value.toLowerCase().trim() : '';
    const statusSelecionado = statusFilter ? statusFilter.value : 'todos';
    let visiveis = 0;

    rows.forEach((row) => {
        const textoLinha = row.textContent.toLowerCase();
        const statusLinha = row.getAttribute('data-status');

        const bateTexto = textoLinha.includes(termo);
        const bateStatus = statusSelecionado === 'todos' || statusLinha === statusSelecionado;

        if (bateTexto && bateStatus) {
            row.style.display = '';
            visiveis++;
        } else {
            row.style.display = 'none';
        }
    });

    if (totalVisible) {
        totalVisible.textContent = visiveis;
    }
}

if (searchInput) {
    searchInput.addEventListener('input', filtrarProdutos);
}

if (statusFilter) {
    statusFilter.addEventListener('change', filtrarProdutos);
}