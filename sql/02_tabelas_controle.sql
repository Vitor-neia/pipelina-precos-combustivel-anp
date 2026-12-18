CREATE TABLE IF NOT EXISTS controle.ingestao_execucoes (
    id          INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    iniciado_em TIMESTAMP NOT NULL,
    finalizado_em TIMESTAMP NOT NULL,
    fonte         VARCHAR(100) NOT NULL,
    url           TEXT NOT NULL,
    status        VARCHAR(20) NOT NULL
                  CHECK (status IN ('SUCESSO', 'SEM_ALTERACAO', 'FALHA')),
    nome_arquivo VARCHAR(255),
    hash_sha256 CHAR(64),
    tamanho_bytes BIGINT,
    mensagem_erro TEXT
);