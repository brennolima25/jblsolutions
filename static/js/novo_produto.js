const formNovoProduto = document.getElementById('formNovoProduto');
const btnLimpar = document.getElementById('btnLimpar');

if (btnLimpar && formNovoProduto) {
    btnLimpar.addEventListener('click', () => {
        formNovoProduto.reset();
    });
}