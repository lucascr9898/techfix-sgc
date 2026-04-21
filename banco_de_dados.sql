-- =====================================================
-- TechFix SGC — Script de Criação do Banco de Dados
-- Sistema de Gestão Comercial para Assistência Técnica
-- =====================================================

-- Tabela de Usuários
CREATE TABLE IF NOT EXISTS usuarios (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    username    VARCHAR(150) NOT NULL UNIQUE,
    password    VARCHAR(128) NOT NULL,
    first_name  VARCHAR(150) DEFAULT '',
    last_name   VARCHAR(150) DEFAULT '',
    email       VARCHAR(254) DEFAULT '',
    perfil      VARCHAR(20)  NOT NULL DEFAULT 'FUNCIONARIO',
    is_active   BOOLEAN NOT NULL DEFAULT 1,
    is_staff    BOOLEAN NOT NULL DEFAULT 0,
    is_superuser BOOLEAN NOT NULL DEFAULT 0,
    date_joined DATETIME NOT NULL,
    last_login  DATETIME,
    CONSTRAINT chk_perfil CHECK (perfil IN ('ADMIN','FUNCIONARIO'))
);

-- Tabela de Clientes
CREATE TABLE IF NOT EXISTS clientes (
    id        INTEGER PRIMARY KEY AUTOINCREMENT,
    nome      VARCHAR(200) NOT NULL,
    cpf       VARCHAR(14)  NOT NULL UNIQUE,
    email     VARCHAR(254) NOT NULL,
    telefone  VARCHAR(20)  NOT NULL,
    endereco  VARCHAR(300) DEFAULT '',
    criado_em DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- Tabela de Produtos
CREATE TABLE IF NOT EXISTS produtos (
    id                 INTEGER PRIMARY KEY AUTOINCREMENT,
    nome               VARCHAR(200) NOT NULL,
    descricao          TEXT DEFAULT '',
    preco              DECIMAL(10,2) NOT NULL,
    quantidade_estoque INTEGER NOT NULL DEFAULT 0,
    estoque_minimo     INTEGER NOT NULL DEFAULT 5,
    categoria          VARCHAR(20) NOT NULL DEFAULT 'OUTRO',
    criado_em          DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT chk_preco CHECK (preco >= 0),
    CONSTRAINT chk_estoque CHECK (quantidade_estoque >= 0),
    CONSTRAINT chk_categoria CHECK (categoria IN ('HARDWARE','SOFTWARE','SERVICO','ACESSORIO','OUTRO'))
);

-- Tabela de Vendas
CREATE TABLE IF NOT EXISTS vendas (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    data        DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    cliente_id  INTEGER NOT NULL,
    usuario_id  INTEGER NOT NULL,
    valor_total DECIMAL(12,2) NOT NULL DEFAULT 0,
    status      VARCHAR(20) NOT NULL DEFAULT 'CONCLUIDA',
    observacoes TEXT DEFAULT '',
    FOREIGN KEY (cliente_id) REFERENCES clientes(id),
    FOREIGN KEY (usuario_id) REFERENCES usuarios(id),
    CONSTRAINT chk_status CHECK (status IN ('ABERTA','CONCLUIDA','CANCELADA'))
);

-- Tabela de Itens de Venda
CREATE TABLE IF NOT EXISTS itens_venda (
    id             INTEGER PRIMARY KEY AUTOINCREMENT,
    venda_id       INTEGER NOT NULL,
    produto_id     INTEGER NOT NULL,
    quantidade     INTEGER NOT NULL,
    preco_unitario DECIMAL(10,2) NOT NULL,
    FOREIGN KEY (venda_id) REFERENCES vendas(id) ON DELETE CASCADE,
    FOREIGN KEY (produto_id) REFERENCES produtos(id),
    CONSTRAINT chk_quantidade CHECK (quantidade > 0)
);

-- Índices para melhorar performance
CREATE INDEX IF NOT EXISTS idx_clientes_cpf    ON clientes(cpf);
CREATE INDEX IF NOT EXISTS idx_clientes_nome   ON clientes(nome);
CREATE INDEX IF NOT EXISTS idx_produtos_nome   ON produtos(nome);
CREATE INDEX IF NOT EXISTS idx_vendas_data     ON vendas(data);
CREATE INDEX IF NOT EXISTS idx_vendas_cliente  ON vendas(cliente_id);
CREATE INDEX IF NOT EXISTS idx_itens_venda     ON itens_venda(venda_id);

-- =====================================================
-- DADOS DE EXEMPLO
-- =====================================================

INSERT INTO clientes (nome, cpf, email, telefone, endereco) VALUES
('João Pedro Alves', '12345678901', 'joao@email.com', '(64) 99123-4567', 'Rua das Flores, 123 - Formosa/GO'),
('Maria Fernanda Costa', '98765432100', 'maria@email.com', '(64) 98765-4321', 'Av. Brasil, 456 - Formosa/GO'),
('Carlos Eduardo Lima', '11122233344', 'carlos@email.com', '(64) 99000-1111', 'Rua Goiás, 789 - Formosa/GO');

INSERT INTO produtos (nome, descricao, preco, quantidade_estoque, estoque_minimo, categoria) VALUES
('Memória RAM 8GB DDR4',    'Memória DDR4 2666MHz',           129.90, 15, 3, 'HARDWARE'),
('SSD 240GB SATA',          'SSD 2.5" para notebooks',        179.90, 10, 3, 'HARDWARE'),
('Cabo HDMI 1.8m',          'Cabo HDMI 2.0 4K',                29.90, 25, 5, 'ACESSORIO'),
('Formatação e Reinstalação','Serviço completo de formatação', 120.00,  0, 0, 'SERVICO'),
('Antivírus 1 Ano',         'Licença anual antivírus',         89.90, 20, 5, 'SOFTWARE'),
('Teclado USB',             'Teclado ABNT2 USB',               69.90, 12, 4, 'ACESSORIO'),
('Mouse Óptico',            'Mouse USB 1200DPI',                35.90, 18, 5, 'ACESSORIO'),
('Pasta Térmica',           'Pasta térmica processador',        15.90,  8, 5, 'ACESSORIO');
