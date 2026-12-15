/* =========================================================
   Copiar, compartilhar e enviar pelo WhatsApp
   - data-copiar="#id":        copia o texto do elemento
   - data-compartilhar="#id":  abre o menu de compartilhar do celular
   - data-whatsapp="55DDDNUM": monta o link do WhatsApp com o texto
   ========================================================= */

function textoDe(seletor) {
    const elemento = document.querySelector(seletor);
    return elemento ? elemento.textContent.trim() : "";
}

async function copiarTexto(texto) {
    // A API moderna só funciona em HTTPS ou no localhost
    if (navigator.clipboard && window.isSecureContext) {
        await navigator.clipboard.writeText(texto);
        return;
    }
    const campo = document.createElement("textarea");
    campo.value = texto;
    campo.setAttribute("readonly", "");
    campo.style.position = "fixed";
    campo.style.opacity = "0";
    document.body.appendChild(campo);
    campo.select();
    document.execCommand("copy");
    campo.remove();
}

document.addEventListener("DOMContentLoaded", () => {
    document.querySelectorAll("[data-copiar]").forEach((botao) => {
        const rotuloOriginal = botao.textContent;
        botao.addEventListener("click", async () => {
            try {
                await copiarTexto(textoDe(botao.dataset.copiar));
                botao.textContent = "Copiado";
                botao.classList.add("copiado");
            } catch {
                botao.textContent = "Não foi possível copiar";
            }
            setTimeout(() => {
                botao.textContent = rotuloOriginal;
                botao.classList.remove("copiado");
            }, 2000);
        });
    });

    document.querySelectorAll("[data-whatsapp]").forEach((link) => {
        const texto = encodeURIComponent(textoDe(link.dataset.texto));
        link.href = `https://wa.me/${link.dataset.whatsapp}?text=${texto}`;
    });

    if (navigator.share) {
        document.querySelectorAll("[data-compartilhar]").forEach((botao) => {
            botao.hidden = false;
            botao.addEventListener("click", () => {
                navigator.share({ text: textoDe(botao.dataset.compartilhar) }).catch(() => {});
            });
        });
    }
});
