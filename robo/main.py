import sys
from config.settings import carregar_config, exibir_config
from modules.logger import configurar_logger
from modules.estado import GerenciadorEstado
from modules.lote import processar_lotes


def executar_comando(comando: str, limpar_estado: bool = False) -> int:
    cfg = carregar_config()
    cfg.DIR_SAIDA.mkdir(parents=True, exist_ok=True)
    logger = configurar_logger(cfg.DIR_SAIDA)
    estado = GerenciadorEstado(cfg.DIR_ESTADO)

    if limpar_estado:
        estado.limpar()
        logger.info("Estado anterior removido (--limpar-estado).")

    try:
        if comando == "config":
            exibir_config(cfg)
            return 0
        if comando == "lote":
            processar_lotes(cfg, logger)
            return 0
        if comando in ("desktop", "catalogo", "faturas", "erp", "portal", "email"):
            logger.info(f"Modulo '{comando}' em construcao.")
            return 0
        if comando == "tudo":
            for etapa in ["lote", "catalogo", "faturas", "erp", "portal", "email"]:
                rc = executar_comando(etapa, limpar_estado=False)
                if rc != 0:
                    return rc
            return 0
        print(f"Comando desconhecido: {comando}")
        return 1
    except Exception as exc:
        logger.exception(f"Erro nao esperado em '{comando}': {exc}")
        return 1


def menu_interativo() -> int:
    opcoes = {"1": "config", "2": "lote", "3": "desktop", "4": "catalogo", "5": "faturas", "6": "erp", "7": "portal", "8": "email", "9": "tudo"}
    while True:
        print("\n=== CONTAFACIL BPO - ROBO CONTAS A PAGAR ===")
        for k, v in opcoes.items():
            print(f"{k} - {v}")
        print("0 - Sair")
        escolha = input("Escolha uma opcao: ").strip()
        if escolha == "0":
            return 0
        if escolha not in opcoes:
            print("Opcao invalida.")
            continue
        executar_comando(opcoes[escolha])


def main() -> int:
    args = sys.argv[1:]
    if not args:
        return menu_interativo()
    return executar_comando(args[0].lower(), limpar_estado="--limpar-estado" in args[1:])


if __name__ == "__main__":
    sys.exit(main())
