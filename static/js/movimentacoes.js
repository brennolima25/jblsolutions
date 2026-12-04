const searchMov = document.getElementById('searchMov');
const tipoFilter = document.getElementById('tipoFilter');
const movRows = document.querySelectorAll('#movTableBody tr');

function filtrarMovimentacoes() {
    const termo = searchMov ? searchMov.value.toLowerCase().trim() : '';
    const tipoSelecionado = tipoFilter ? tipoFilter.value : 'todos';

    movRows.forEach((row) => {
        const textoLinha = row.textContent.toLowerCase();
        const tipoLinha = row.getAttribute('data-tipo');

        const bateTexto = textoLinha.includes(termo);
        const bateTipo = tipoSelecionado === 'todos' || tipoLinha === tipoSelecionado;

        row.style.display = bateTexto && bateTipo ? '' : 'none';
    });
}

if (searchMov) {
    searchMov.addEventListener('input', filtrarMovimentacoes);
}

if (tipoFilter) {
    tipoFilter.addEventListener('change', filtrarMovimentacoes);
}