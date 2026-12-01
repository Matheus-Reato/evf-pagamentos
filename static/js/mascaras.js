/* =========================================================
   Máscaras de campos: telefone, CPF e CNPJ
   Aplicadas pelo atributo name do campo (gerado pelo Django
   a partir do nome do campo no model).
   ========================================================= */

function somenteDigitos(valor) {
    return valor.replace(/\D/g, "");
}

function mascaraTelefone(valor) {
    const d = somenteDigitos(valor).slice(0, 11);
    if (d.length <= 2) return d.length ? `(${d}` : "";
    if (d.length <= 6) return `(${d.slice(0, 2)}) ${d.slice(2)}`;
    if (d.length <= 10) return `(${d.slice(0, 2)}) ${d.slice(2, 6)}-${d.slice(6)}`;
    return `(${d.slice(0, 2)}) ${d.slice(2, 7)}-${d.slice(7)}`;
}

function mascaraCpf(valor) {
    const d = somenteDigitos(valor).slice(0, 11);
    return d
        .replace(/^(\d{3})(\d)/, "$1.$2")
        .replace(/^(\d{3})\.(\d{3})(\d)/, "$1.$2.$3")
        .replace(/\.(\d{3})(\d{1,2})$/, ".$1-$2");
}

function mascaraCnpj(valor) {
    const d = somenteDigitos(valor).slice(0, 14);
    return d
        .replace(/^(\d{2})(\d)/, "$1.$2")
        .replace(/^(\d{2})\.(\d{3})(\d)/, "$1.$2.$3")
        .replace(/\.(\d{3})(\d)/, ".$1/$2")
        .replace(/(\d{4})(\d{1,2})$/, "$1-$2");
}

const MASCARAS = {
    telefone: { funcao: mascaraTelefone, tamanho: 15, exemplo: "(54) 99999-9999" },
    cpf: { funcao: mascaraCpf, tamanho: 14, exemplo: "000.000.000-00" },
    cnpj: { funcao: mascaraCnpj, tamanho: 18, exemplo: "00.000.000/0000-00" },
};

document.addEventListener("DOMContentLoaded", () => {
    Object.entries(MASCARAS).forEach(([nome, config]) => {
        document.querySelectorAll(`input[name="${nome}"]`).forEach((campo) => {
            campo.setAttribute("inputmode", "numeric");
            campo.setAttribute("maxlength", config.tamanho);
            if (!campo.placeholder) campo.placeholder = config.exemplo;

            // Formata o valor que já veio do banco (tela de edição)
            campo.value = config.funcao(campo.value);

            campo.addEventListener("input", () => {
                campo.value = config.funcao(campo.value);
            });
        });
    });
});
