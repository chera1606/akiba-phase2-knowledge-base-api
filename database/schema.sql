-- =====================================================
-- 1. USERS TABLE
-- =====================================================

CREATE TABLE users (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    full_name VARCHAR(120) NOT NULL,
    email VARCHAR(255) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,

    created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT chk_users_full_name
        CHECK (TRIM(full_name) <> ''),

    CONSTRAINT chk_users_email
        CHECK (TRIM(email) <> ''),

    CONSTRAINT chk_users_password_hash
        CHECK (TRIM(password_hash) <> '')
);

-- =====================================================
-- 2. CATEGORIES TABLE
-- =====================================================

CREATE TABLE categories (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name VARCHAR(100) NOT NULL UNIQUE,
    slug VARCHAR(120) NOT NULL UNIQUE,
    description TEXT,

    created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT chk_categories_name
        CHECK (TRIM(name) <> ''),

    CONSTRAINT chk_categories_slug
        CHECK (TRIM(slug) <> '')
);

-- =====================================================
-- 3. TAGS TABLE.
-- =====================================================

CREATE TABLE tags (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name VARCHAR(50) NOT NULL UNIQUE,
    slug VARCHAR(60) NOT NULL UNIQUE,

    created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT chk_tags_name
        CHECK (TRIM(name) <> ''),

    CONSTRAINT chk_tags_slug
        CHECK (TRIM(slug) <> '')
);

-- =====================================================
-- 4. DOCUMENTS TABLE
-- =====================================================

CREATE TABLE documents (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    title VARCHAR(200) NOT NULL,
    slug VARCHAR(220) NOT NULL UNIQUE,
    summary TEXT,
    content TEXT NOT NULL,
    status VARCHAR(20) NOT NULL DEFAULT 'draft',

    author_id INTEGER NOT NULL,
    category_id INTEGER NOT NULL,

    published_at TIMESTAMPTZ,
    created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT chk_documents_title
        CHECK (TRIM(title) <> ''),

    CONSTRAINT chk_documents_slug
        CHECK (TRIM(slug) <> ''),

    CONSTRAINT chk_documents_status
        CHECK (status IN ('draft', 'published', 'archived')),

    CONSTRAINT fk_documents_author
        FOREIGN KEY (author_id)
        REFERENCES users(id)
        ON DELETE RESTRICT,

    CONSTRAINT fk_documents_category
        FOREIGN KEY (category_id)
        REFERENCES categories(id)
        ON DELETE RESTRICT
);

-- =====================================================
-- 5. DOCUMENT_TAGS TABLE
-- =====================================================

CREATE TABLE document_tags (
    document_id INTEGER NOT NULL,
    tag_id INTEGER NOT NULL,

    assigned_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT pk_document_tags
        PRIMARY KEY (document_id, tag_id),

    CONSTRAINT fk_document_tags_document
        FOREIGN KEY (document_id)
        REFERENCES documents(id)
        ON DELETE CASCADE,

    CONSTRAINT fk_document_tags_tag
        FOREIGN KEY (tag_id)
        REFERENCES tags(id)
        ON DELETE CASCADE
);